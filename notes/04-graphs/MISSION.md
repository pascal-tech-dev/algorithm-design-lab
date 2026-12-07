# Mission: Graph Algorithms from First Principles

## Why
Work through the core graph algorithms unit of *Algorithm Design* (Kleinberg & Tardos, Ch. 3; cross-referenced with Erickson and CLRS) by implementing and thoroughly testing every algorithm from scratch in `src/graphs/`. By the end, I want to be able to design, implement, reason about, and debug fundamental graph algorithms in clean Python without reaching for memorized templates.

## Success looks like
- Implement a clean, reusable graph representation in `src/graphs/` and explain its space/time trade-offs against an adjacency matrix.
- Implement and test **BFS** and **DFS** from scratch in `src/graphs/`, including unweighted shortest-path reconstruction.
- Implement and test **Connected Components** and **Bipartiteness Testing** (with odd-cycle witness or 2-coloring).
- Implement and test **Topological Sorting** (both Kahn's algorithm and DFS finish-order) with cycle detection on directed graphs.
- Implement and test **Strongly Connected Components** (Kosaraju's algorithm and condensation DAG reasoning).
- Explain the key invariant and linear-time \(O(|V| + |E|)\) argument behind each algorithm.

## Constraints
- **Code-heavy practice**: Brief HTML concept lesson + printable reference sheet, with primary practice happening directly in `src/graphs/` and verified via `uv run pytest` and `uv run ruff`.
- **Self-contained learning**: No external community recommendations needed; focus on primary texts, reference sheets, and hands-on coding.
- **Stack**: Python 3.13 (standard library only for `src/graphs/`), `pytest`, `ruff`.

## Out of scope
- Weighted shortest paths (Dijkstra, Bellman-Ford, Floyd-Warshall), Minimum Spanning Trees, and Network Flow — save for a later expansion once this core graph unit is solid (unless explicitly added to the syllabus).
