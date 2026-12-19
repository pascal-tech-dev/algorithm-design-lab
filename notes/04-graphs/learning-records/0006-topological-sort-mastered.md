# Topological Sort Mastered

The learner implemented both topological sorts: reverse Full-DFS finish order, and Kahn’s FIFO source queue, returning `None` when a directed cycle remains. Lesson 0006 can read finish order on a cyclic digraph and can check that a condensation is a DAG with the topological-sort functions already written.

## Evidence
- `src/graphs/topo.py` rejects undirected input, reverses `dfs(graph).finish` when no back edge is present, and runs Kahn with one in-degree pass and a `deque`.
- Re-ran on Dec 19, 2026: `uv run pytest tests/graphs` — 61 passed. `uv run ruff check src/graphs tests/graphs` clean.

## Implications
- Lesson 0006 teaches strongly connected components and the condensation DAG. It uses `dfs(graph).finish` and `graph.transpose()`. It does not re-teach topological sort, and it does not teach Tarjan’s single-pass algorithm.
- `dfs` seeds in `vertices()` order, so the second Kosaraju pass cannot be a bare `dfs(graph.transpose())`.
