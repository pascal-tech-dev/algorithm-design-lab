# Teaching Notes

## Workspace Layout
- **Teaching workspace root**: `notes/04-graphs/` (`MISSION.md`, `RESOURCES.md`, `NOTES.md`, `lessons/`, `reference/`, `learning-records/`, `assets/`).
- **Code & tests**: `src/graphs/` and `tests/graphs/` (mirroring `src/`, per `pyproject.toml`).

## Learner Preferences
- **Goal**: Working through *Algorithm Design* (Kleinberg & Tardos / Erickson / CLRS) by implementing and testing graph algorithms from scratch in `src/graphs/`.
- **Starting level**: Rusty on BFS/DFS and trees; comfortable with Python 3.13, `pytest`, and standard data structures.
- **Practice style**: Code-heavy — keep HTML lessons brief and sharp, pair them with printable reference sheets, and put the main retrieval/skill practice in `src/graphs/` with `pytest` suites.
- **Communities**: Opted out (`no_communities`). Keep learning self-contained inside this workspace.

## Planned Graph Syllabus (8 topics across 6 lessons)
1. **Lesson 0001 — Graph Fundamentals & Representation** (*Graph fundamentals* + *Graph Representation*) → Build `src/graphs/graph.py` + `tests/graphs/test_graph_representation.py`.
2. **Lesson 0002 — Breadth-First Search & Unweighted Shortest Paths** (*BFS* + *Unweighted Shortest Path*) → Build BFS traversal, distances, and shortest-path reconstruction.
3. **Lesson 0003 — Connected Components & Bipartiteness Testing** (*Connected Components* + *Bipartite Tests*) → Full-BFS component partitioning and 2-coloring / odd-cycle witness.
4. **Lesson 0004 — Depth-First Search & Edge Classification** (*DFS*) → Recursive/iterative DFS, entry/exit timestamps, tree/back/forward/cross edges, cycle detection.
5. **Lesson 0005 — DAGs & Topological Sorting** (*Topological Sorting*) → Kahn's in-degree queue and DFS reverse postorder, handling cycles.
6. **Lesson 0006 — Strongly Connected Components** (*Strongly Connected Components*) → Transpose graph, Kosaraju's two-pass DFS, condensation DAG.

*(Learner noted they may add more topics later.)*

## Status
- Lessons 0001–0003 are implemented. The graphs suite was green (36 tests) before Lesson 0004.
- Lesson 0004 is the active exercise: `src/graphs/dfs.py` is scaffolded and `tests/graphs/test_dfs.py` is the feedback loop. Do not re-teach representation, BFS, components, or bipartiteness.
