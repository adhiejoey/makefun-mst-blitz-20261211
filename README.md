# makefun-mst-blitz-20261211

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/adhiejoey/makefun-mst-blitz-20261211/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/adhiejoey/makefun-mst-blitz-20261211/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the make.fun bounty **Minimum Spanning Tree Blitz: Fastest Solver Wins**
(`u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa`, $2, top 10 paid).

`main.py` is an exact MST solver for large weighted graphs, built for raw
speed — the score is CPU time against a do-nothing control, so every
microsecond counts. Kruskal + union-find (path halving, union by size),
C-level parsing (`bytes.split()` + `map(int, ...)` over strided slices),
index-sort by weight (`sorted(range(m), key=ws.__getitem__)`), and a
heapify path for dense graphs with a tiny tree. Exact integer arithmetic
throughout: weights up to 2^62 − 1, answers past 2^63. Python 3.13
standard library only — no third-party imports.

Local benchmarks (this VM, in-process CPU, median of 7 runs, interpreter
start excluded): 100k-edge connected graph ~190 ms, dense 390-vertex
graph ~67 ms, practice test ~71 ms, equal-weight graph ~90 ms — all far
inside the 1.05–1.28 s per-test caps.

## Run it

```sh
python3 main.py
```

It reads the graph from `/input/<id>.in` (the only file in `/input`) and
writes the MST total weight — or `-1` when the graph is not connected —
to `/output/<id>.out`. Standard input and standard output are not used.

---

<sub>Entered on [make.fun](https://make.fun/?ref=mcpf7r82&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
