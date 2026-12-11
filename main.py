#!/usr/bin/env python3
"""Minimum Spanning Tree Blitz — fastest exact solver.

Reads one graph from /input/<id>.in (the only file in /input) and writes
the total weight of its minimum spanning tree — or -1 when the graph is
not connected — to /output/<id>.out.

Input format: first line "n m", then m lines "u v w" (0-based vertices,
0 <= w < 2**62). n >= 1, m may be 0. Loops and repeated edges may occur.

Algorithm: Kruskal with union-find (path halving + union by size).
Speed matters here (score = CPU time vs a do-nothing control), so:
  * parse with C-level primitives only: bytes.split() + map(int, ...)
    over strided slices, no per-line Python loop;
  * order edges by weight with sorted(range(m), key=ws.__getitem__) —
    sorting small int keys beats sorting (w, u, v) tuples, and beats a
    6-pass pure-Python radix sort ~5x on 100k edges (measured);
  * when the tree is tiny vs the edge count (need * 128 < m, e.g. the
    dense 390-vertex test), heapify + pop the lightest edges instead of
    a full sort — measured faster only in that regime, so it is gated;
  * union-find loop is fully inlined (no find() call per edge) and
    stops as soon as n-1 tree edges are taken.
Exact integer arithmetic throughout: weights up to 2**62-1 and answers
past 2**63, so no floats anywhere.
Python 3.13 standard library only.
"""

import heapq
import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def solve(data):
    """Return the MST total weight, or -1 if disconnected."""
    t = data.split()
    n = int(t[0])
    m = int(t[1])
    if n == 1:
        return 0
    if m == 0:
        return -1

    ws = list(map(int, t[4::3]))
    us = list(map(int, t[2::3]))
    vs = list(map(int, t[3::3]))

    parent = list(range(n))
    size = [1] * n
    par = parent
    total = 0
    taken = 0
    need = n - 1

    if need * 128 < m:
        # Dense graph, tiny tree: heapify once, pop lightest first.
        heap = list(zip(ws, range(m)))
        heapq.heapify(heap)
        pop = heapq.heappop
        while heap:
            w, i = pop(heap)
            u = us[i]
            v = vs[i]
            ru = u
            while par[ru] != ru:
                par[ru] = par[par[ru]]
                ru = par[ru]
            rv = v
            while par[rv] != rv:
                par[rv] = par[par[rv]]
                rv = par[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                par[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    break
    else:
        order = sorted(range(m), key=ws.__getitem__)
        for i in order:
            u = us[i]
            v = vs[i]
            ru = u
            while par[ru] != ru:
                par[ru] = par[par[ru]]
                ru = par[ru]
            rv = v
            while par[rv] != rv:
                par[rv] = par[par[rv]]
                rv = par[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                par[rv] = ru
                size[ru] += size[rv]
                total += ws[i]
                taken += 1
                if taken == need:
                    break

    return total if taken == need else -1


def main():
    names = os.listdir(INPUT_DIR)
    # The harness mounts exactly one file, "<id>.in". Prefer it by suffix
    # so a stray extra entry in /input can never send us the wrong file.
    name = None
    for cand in names:
        if cand.endswith(".in"):
            name = cand
            break
    if name is None:
        name = names[0]
    in_path = os.path.join(INPUT_DIR, name)
    with open(in_path, "rb") as f:
        data = f.read()
    answer = solve(data)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, out_name), "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
