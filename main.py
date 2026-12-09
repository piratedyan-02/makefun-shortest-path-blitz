#!/usr/bin/env python3
"""Single-source shortest path solver for the make.fun bounty
"Shortest Path Blitz: Fastest Solver Wins"
($2, https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6),
by @piratedyan-02.

Reads one case from stdin: N M Q, then M lines u v w (directed edge u -> v
of non-negative integer weight w), then Q lines s t. Writes one line per
query: the exact minimum total weight from s to t, or -1 if unreachable.

Method: Dijkstra with a binary heap, one run per distinct query source,
stopping as soon as every target of that source is settled. Node indexing
is auto-detected: any id equal to N means the input is 1-based.

Deterministic: the same input always produces the same bytes.
Standard library only, no network.
"""

import sys
from heapq import heappush, heappop

INF = 1 << 62


def solve() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n, m, q = data[0], data[1], data[2]
    idx = 3
    edges = []
    max_id = -1
    min_id = 1 << 30
    for _ in range(m):
        u, v, w = data[idx], data[idx + 1], data[idx + 2]
        idx += 3
        edges.append((u, v, w))
        if u > max_id:
            max_id = u
        if v > max_id:
            max_id = v
        if u < min_id:
            min_id = u
        if v < min_id:
            min_id = v
    queries = []
    for _ in range(q):
        s, t = data[idx], data[idx + 1]
        idx += 2
        queries.append((s, t))
        if s > max_id:
            max_id = s
        if t > max_id:
            max_id = t
        if s < min_id:
            min_id = s
        if t < min_id:
            min_id = t

    # 1-based input iff some id equals n (a 0-based id can never be n);
    # any id of 0 proves 0-based; otherwise default to 0-based.
    one_based = max_id == n and min_id >= 1
    if one_based:
        edges = [(u - 1, v - 1, w) for u, v, w in edges]
        queries = [(s - 1, t - 1) for s, t in queries]

    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        if 0 <= u < n and 0 <= v < n:
            adj[u].append((v, w))

    # Group queries by source.
    by_source = {}
    for i, (s, t) in enumerate(queries):
        if 0 <= s < n and 0 <= t < n:
            by_source.setdefault(s, []).append((i, t))
    answers = [-1] * q
    for i, (s, t) in enumerate(queries):
        if s == t and 0 <= s < n:
            answers[i] = 0

    push = heappush
    pop = heappop
    for s, group in by_source.items():
        targets = {t for _, t in group}
        pending = set(targets)
        pending.discard(s)
        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        while heap and pending:
            du, u = pop(heap)
            if du != dist[u]:
                continue
            if u in pending:
                pending.discard(u)
                if not pending:
                    break
            for v, w in adj[u]:
                nd = du + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        for i, t in group:
            if s != t and dist[t] != INF:
                answers[i] = dist[t]

    sys.stdout.write("\n".join(str(a) for a in answers))
    if answers:
        sys.stdout.write("\n")


if __name__ == "__main__":
    solve()
