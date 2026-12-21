# Prior Graphs Mastery and Rusty Greedy Background

The learner finished the graphs unit: `Graph` representation, BFS, connected components and bipartiteness, DFS and edge classification, topological sort (Kahn and DFS), and strongly connected components (Kosaraju and condensation). They have seen interval scheduling or Dijkstra before, but are rusty on optimality proofs and on writing those algorithms cleanly from scratch.

## Evidence
- Self-reported at the start of this unit (21 Dec 2026): graphs unit finished; greedy prior is `rusty`.
- Graphs learning records 0002–0006 and working implementations in `src/graphs/`.

## Implications
- Do not re-teach BFS, DFS, topological sort, or SCC. Dijkstra may reuse the BFS parent-pointer reconstruction idea; Kruskal’s cycle test may reuse connectivity, but the slides want union-find.
- Start Part I at coin changing and the three proof styles. Keep lessons short; put retrieval in `src/greedy/` and quizzes.
- `Graph` has no edge weights. Settle `WeightedGraph` versus extending `Graph` before any Dijkstra or MST scaffold.
