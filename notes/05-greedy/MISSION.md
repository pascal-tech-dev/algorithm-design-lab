# Mission: Greedy Algorithms from First Principles

## Why
Continue *Algorithm Design* (Kleinberg & Tardos, Ch. 4) the same way as the graphs unit: implement every algorithm on the course slides from scratch in `src/greedy/`, and know which structure each greedy rule needs (sort-and-scan, priority queue, union-find, or a shortest-path tree).

## Success looks like
- Implement and `pytest` every Part I and Part II algorithm on the slides: cashier’s algorithm, interval scheduling, interval partitioning, earliest-deadline-first lateness, Dijkstra, Prim, Kruskal, single-link clustering, and min-cost arborescences.
- For each algorithm, name the greedy choice, the data structure that makes the scan cheap, and the running time.
- Prove optimality with the matching technique: greedy stays ahead, a structural bound (depth), an exchange argument, or the cut property.
- Give a counterexample when a plausible greedy rule is wrong (non-canonical coins, earliest start time, 0-1 knapsack).

## Constraints
- **Code-heavy practice**: Brief HTML lesson + printable reference sheet + quiz; primary practice is writing the algorithm bodies in `src/greedy/` against `pytest`.
- **You write every implementation.** Lessons scaffold signatures, docstrings, and `raise NotImplementedError` only.
- **Build on graphs.** Representation, BFS, DFS, topological sort, and SCC are already in hand. Do not re-teach them.
- **Stack**: Python 3.13, standard library only in `src/`, `pytest`, `ruff`. Verify with `uv run pytest` and `uv run ruff check`.
- **Self-contained**: no community recommendations.

## Out of scope
- Optimal caching / farthest-in-future (Wayne’s revised Part I; not in the local 116-page deck).
- Huffman codes (named on an intro slide; KT §4.8 is not a section of this deck).
- Borůvka’s algorithm (Wayne’s revised Part II; local slides cover Prim and Kruskal).
- Bellman–Ford and negative-length shortest paths, except as the reason Dijkstra needs \(\ell_e \ge 0\).
- Weighted interval scheduling and 0-1 knapsack as DP problems (Ch. 6).
- Changing `src/graphs/graph.py` until the weighted-graph design decision is made, before the Dijkstra lesson.
