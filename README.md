# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/guluguluyuyu-hue/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/guluguluyuyu-hue/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the make.fun bounty "Minimum Spanning Tree Blitz: Fastest Solver
Wins" ($2 prize pool, 10 paid places): an exact, fast MST solver in
Python 3.13 (standard library only).

`main.py` reads the graph from the only file in `/input` (`<id>.in`:
`n m`, then `m` lines `u v w`, weights `0 <= w < 2**62`) and writes
`/output/<id>.out` with one line: the total weight of a minimum spanning
tree, or `-1` when the graph is not connected. A one-vertex graph is
connected and its answer is `0`.

Referral code: b55cwpv7

## Method

Kruskal's algorithm: sort the edges by exact integer weight, then
union-find (path halving + union by size).

- The whole input is read as bytes and split once with the C-level
  `bytes.split` + `map(int, ...)`; edges are built as `(w, u, v)` tuples
  via strided `zip`, so `list.sort` compares weights first in C.
- Loops are dropped while parsing (no spanning tree uses them); repeated
  edges and equal weights are handled naturally by the sort and the
  union-find. The scan stops as soon as `n - 1` tree edges are taken, so
  on dense graphs most sorted edges are never examined.
- If there are fewer than `n - 1` non-loop edges the graph is
  disconnected, and `-1` is returned without sorting.
- All weights stay exact Python ints: nothing is read or ordered as a
  float, and the total is written in full (it can pass `2**63`).
- No input is read from stdin and nothing is printed to stdout: the
  grader closes stdin and ignores stdout.

## Verification

`test_solver.py` (run: `python3 test_solver.py`) checks all 7 public
examples from the kit against their reference outputs, 300 random small
graphs (including zero weights, weights above `2**53`, duplicates and
loops) against an independent Prim implementation, and hidden-test-shaped
graphs (long chain, repeated weights 1–3, star, isolated vertex,
zeros and giants) against the same reference.

## Benchmark (this machine, Python 3.12)

- Max-size sparse graph (50,000 vertices, 100,000 edges, ~3.1 MB input):
  ~0.23 s median over 5 runs.
- Dense graph (390 vertices, all 75,855 pairs): ~0.12 s.
- Practice example (17,600 vertices, 50,600 edges): well under its
  1.5 s cap.
