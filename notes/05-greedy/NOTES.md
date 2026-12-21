# Teaching Notes

## Workspace Layout
- **Teaching workspace root**: `notes/05-greedy/` (`MISSION.md`, `RESOURCES.md`, `NOTES.md`, `lessons/`, `reference/`, `learning-records/`, `assets/`).
- **Code & tests**: `src/greedy/` and `tests/greedy/`.
- **Primary slides**: `notes/05-greedy/sources/05-greedy_algorithms.pdf` (116 pages, local only; gitignored because the repo is public).

## Learner Preferences
- **Goal**: Continue Kleinberg & Tardos by implementing Ch. 4 the same way as graphs.
- **Starting level**: Finished the graphs unit (representation, BFS, components/bipartite, DFS and edge classification, Kahn + DFS topological sort, Kosaraju + condensation). Has seen interval scheduling or Dijkstra before, but is rusty on proofs and clean implementations.
- **Practice style**: Code-heavy — short HTML lessons, printable reference sheets, quizzes. Main practice is in `src/greedy/` with `pytest`. The learner writes every algorithm body. Scaffold signatures, docstrings, and `raise NotImplementedError`. Never fill in `src/` implementations.
- **Proofs**: Teach greedy stays ahead, exchange argument, and cut property, not only the code.
- **Language**: Lessons and code stay in English. The learner may ask questions in Turkish.
- **Communities**: Opted out. Keep learning self-contained.

## Follow the graphs unit
- Copy structure, tone, and style of `notes/04-graphs/` (lessons, reference sheets, glossary, learning records, shared stylesheet and quiz widget).
- Reuse `src/graphs/` where it fits (`Graph`, `bfs`, `dfs`). `Graph` does not store edge weights. Raise **new `WeightedGraph` vs. extending `Graph`** with the learner before scaffolding Dijkstra / Prim / Kruskal.

## Planned Greedy Syllabus (approved 21 Dec 2026)
1. **Lesson 0001 — Greedy Choice & Coin Changing** (slides 1–12) → `src/greedy/coins.py`. Proof: stays ahead / U.S. replacement table.
2. **Lesson 0002 — Interval Scheduling** (slides 13–23) → earliest-finish-time-first. Proof: stays ahead. Counterexamples: earliest start, shortest interval, fewest conflicts.
3. **Lesson 0003 — Interval Partitioning** (slides 24–30) → earliest-start-time-first + priority queue of classroom finish times. Proof: structural bound (depth).
4. **Lesson 0004 — Scheduling to Minimize Lateness** (slides 31–43) → earliest deadline first. Proof: exchange argument on inversions.
5. **Lesson 0005 — Breakpoints, Fractional Knapsack, Set Cover** (slides 44–57) → furthest-reachable breakpoint; density order; greedy set cover as a non-optimal heuristic.
6. **Checkpoint — Weighted graphs.** `Graph` stores no edge weights. Decide new `WeightedGraph` vs. extending `Graph` before any Dijkstra/MST scaffold.
7. **Lesson 0006 — Dijkstra** (slides 58–67) → non-negative single-source shortest paths. Reuse BFS parent reconstruction; do not re-teach BFS.
8. **Lesson 0007 — MSTs: Cut Property & Prim** (slides 68–79).
9. **Lesson 0008 — Kruskal, Union-Find, Reverse-Delete** (slides 80–83).
10. **Lesson 0009 — Single-Link Clustering** (slides 84–94) → Kruskal stopped at `k` components.
11. **Lesson 0010 — Min-Cost Arborescences** (slides 95–116) → Chu–Liu/Edmonds: cheapest incoming edges, reweight, contract cycles.

Quizzes ask for the matching proof, not only the code.

## Status
- Lesson 0001 is implemented. Re-ran on Dec 21, 2026: `uv run pytest tests/greedy/test_coins.py` — 10 passed. `uv run ruff check src/greedy tests/greedy` clean. Cashier’s algorithm is in `src/greedy/coins.py` (learning record 0002).
- Lesson 0002 is the active exercise: `src/greedy/intervals.py` is scaffolded and `tests/greedy/test_intervals.py` is the feedback loop. Sort by finish, then start, then name. Touching endpoints are compatible (`sj ≥ fj*`). Proof: stays ahead.
- Repo is public: `notes/05-greedy/sources/*.pdf` is in `.gitignore`.
- Do not scaffold Dijkstra/Prim/Kruskal until the weighted-graph design decision.
