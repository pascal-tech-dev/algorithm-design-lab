# Graph Algorithms Resources

## Knowledge

- [Book & Slides: *Algorithm Design* (Ch. 3: Graphs) by Jon Kleinberg & Éva Tardos — Princeton Lecture Slides by Kevin Wayne](https://www.cs.princeton.edu/~wayne/kleinberg-tardos/pdf/03Graphs.pdf) ([Course Index](https://www.cs.princeton.edu/~wayne/kleinberg-tardos/))
  Primary syllabus spine. Use for: formal definitions, BFS layers and bipartiteness proofs, directed connectivity, the DAG/topological-order equivalence, and the linear source-removal pass (`count(w)` and the set of remaining sources).
- [Textbook: *Algorithms* (Ch. 5: Basic Graph Algorithms) by Jeff Erickson](http://jeffe.web.engr.illinois.edu/teaching/algorithms/book/05-graphs.pdf) ([Book Home](https://jeffe.cs.illinois.edu/teaching/algorithms/index.html))
  Free, crystal-clear primary text. Use for: graph fundamentals, representations (adjacency lists vs. adjacency matrices comparison table), and generic graph traversal ("whatever-first search").
- [Textbook: *Algorithms* (Ch. 6: Depth-First Search) by Jeff Erickson](http://jeffe.cs.illinois.edu/teaching/algorithms/book/06-dfs.pdf)
  Deep, rigorous treatment of DFS. Use for: preorder/postorder timestamps, edge classification, sources and sinks, reverse postorder as a topological order, and strongly connected components (Kosaraju and Tarjan).
- [Lecture Notes: MIT OCW 6.006 (Spring 2020) — Lecture 9: Breadth-First Search](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec9/) & [Lecture 10: Depth-First Search](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/f3e349e0eb3288592289d2c81e0c4f4d_MIT6_006S20_lec10.pdf)
  Concise, Python-friendly formulation of graph representations (set/hash-map adjacency lists), shortest-path trees, Full-BFS/Full-DFS, and proofs by induction. Lecture 10 proves that the reverse of a Full-DFS finishing order is a topological order on a DAG.
- [Reference: CP-Algorithms — Graph Traversal & Connectivity](https://cp-algorithms.com/graph/breadth-first-search.html) ([Connected Components](https://cp-algorithms.com/graph/search-for-connected-components.html), [Strongly Connected Components](https://cp-algorithms.com/graph/strongly-connected-components.html))
  Compact algorithmic reference for quick complexity checks and edge-case reminders when implementing. The SCC page is the pass order for Lesson 0006: search `G`, then search the transpose in reverse exit order.
- [Reference: CP-Algorithms — Topological Sorting](https://cp-algorithms.com/graph/topological-sort.html)
  DFS exit times in descending order, and the fact that a topological order need not be unique. Kosaraju itself is on the SCC page.
- [Paper: “Topological sorting of large networks” by A. B. Kahn (Communications of the ACM, 1962)](https://doi.org/10.1145/368996.369025)
  Origin of the predecessor-count method. Use for: the name Kahn, and the cycle check that the number of ordered vertices equals the number of vertices. The lab queue is the Kleinberg–Tardos linear form of that idea.

## Wisdom (Communities)

- The learner opted out of external community recommendations and prefers keeping this workspace self-contained. Do not propose forums, subreddits, or external groups unless asked.

## Gaps

- If the syllabus expands to weighted graphs (Dijkstra, Bellman-Ford, MSTs) or Tarjan's single-pass SCC proof, add verified primary-source links (Erickson Ch. 7–8, Kleinberg & Tardos Ch. 4) before writing those lessons.
