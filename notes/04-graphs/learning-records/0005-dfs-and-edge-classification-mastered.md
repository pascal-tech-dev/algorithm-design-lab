# DFS and Edge Classification Mastered

The learner implemented Full-DFS with a 0-based pre/post clock, four-way directed edge classification, undirected tree/back classification, and cycle detection via a back edge. Lesson 0005 can treat a digraph as a DAG exactly when `has_cycle` is false, and can read a topological order off `DFSResult.finish`.

## Evidence
- `src/graphs/dfs.py` is the learner’s recursive Full-DFS. `visit` is nested, the clock is `nonlocal`, and `pre`, `post`, `parents`, and `edges` are updated in place. `discovery` and `finish` are `tuple[V, ...](sorted(...))`.
- Undirected search skips the edge back to `parents[u]` and ignores a finished second look. A directed 2-cycle is kept, so it is a back edge.
- `has_cycle` is true when `EdgeKind.BACK` is among `dfs(graph).edges.values()`.
- Re-ran on Dec 18, 2026, before Lesson 0005 tests existed: `uv run pytest tests/graphs` — 48 passed. `uv run ruff check src/graphs tests/graphs` clean. Commit `864b58a`.

## Implications
- Lesson 0005 teaches reverse postorder and Kahn’s in-degree queue. It uses the finish tuple and the back-edge test. It does not re-teach representation, BFS, components, bipartiteness, or the four edge classes.
- A cyclic digraph still has a finish order. That fact belongs to strongly connected components (Lesson 0006), not to topological sort.
