[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/piratedyan-02/makefun-shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/piratedyan-02/makefun-shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Shortest Path Blitz: Fastest Solver Wins

Entry for the make.fun bounty **"Shortest Path Blitz: Fastest Solver Wins"**
($2, https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6),
by @piratedyan-02.

A standard-library-only Python 3.13 program that answers single-source
shortest path queries on large sparse directed graphs with non-negative
integer edge weights. Reads one case from stdin (`N M Q`, then `M` edge
lines `u v w`, then `Q` query lines `s t`) and writes one line per query:
the exact minimum total weight, or `-1` when unreachable.

Method: Dijkstra with a binary heap, one run per distinct query source,
stopping as soon as every target of that source is settled. Node indexing
is auto-detected: any id equal to `N` means the input is 1-based.

## Run

```sh
printf '4 4 2\n0 1 1\n1 2 2\n0 2 5\n2 3 1\n0 3\n3 0\n' | python3 main.py
# 4
# -1
```
