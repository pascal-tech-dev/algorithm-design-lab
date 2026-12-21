# Greedy Algorithms Resources

## Knowledge

- Course lecture slides: *Greedy Algorithms* (116 pages), adapted from Kevin Wayne’s Kleinberg–Tardos slides. Local file: `notes/05-greedy/sources/05-greedy_algorithms.pdf` (copyright Pearson-Addison Wesley; not for redistribution).
  Primary syllabus spine, in this order. Part I: coin changing, interval scheduling, interval partitioning, scheduling to minimize lateness, then the extra greedy examples (breakpoints, fractional knapsack, set cover). Part II: Dijkstra, MSTs (Prim, Kruskal, reverse-delete), single-link clustering, min-cost arborescences. Use for: the exact problem statements, counterexamples, and proof outlines this unit follows.
- [Lecture slides: Kevin Wayne, *Greedy Algorithms I*](https://www.cs.princeton.edu/~wayne/kleinberg-tardos/pdf/04GreedyAlgorithmsI.pdf) and [*Greedy Algorithms II*](https://www.cs.princeton.edu/~wayne/kleinberg-tardos/pdf/04GreedyAlgorithmsII.pdf) ([Course index](https://www.cs.princeton.edu/~wayne/kleinberg-tardos/))
  Public revised Wayne slides for the same chapter. Use for: a second pass on the same algorithms when a local slide is figure-heavy. These decks also cover optimal caching and Borůvka, which this unit leaves out of scope.
- [Official Pearson slides: Wayne, *Greedy Algorithms*](https://www.cs.princeton.edu/~wayne/kleinberg-tardos/pearson/04GreedyAlgorithms.pdf)
  Original 1-up Pearson deck. Use for: matching the textbook section numbering (4.1 interval scheduling / partitioning, 4.2 lateness).
- [Textbook: *Algorithms* (Ch. 4: Greedy Algorithms) by Jeff Erickson](http://jeffe.cs.illinois.edu/teaching/algorithms/book/04-greedy.pdf) ([Book home](https://jeffe.cs.illinois.edu/teaching/algorithms/))
  Free primary text. Use for: the exchange-argument habit (start from an optimal solution and swap toward greedy) and class scheduling as earliest-finish-time-first.
- [Textbook: *Algorithms* (Ch. 7: Minimum Spanning Trees) by Jeff Erickson](https://jeffe.cs.illinois.edu/teaching/algorithms/book/07-mst.pdf)
  Use for: safe and useless edges, the generic MST algorithm, and why Prim, Kruskal, and reverse-delete are the same idea with different orders.
- [Textbook: *Algorithms* (Ch. 8: Shortest Paths) by Jeff Erickson](https://jeffe.cs.illinois.edu/teaching/algorithms/book/08-sssp.pdf)
  Use for: relaxation, tentative distances, shortest-path trees versus MSTs, and Dijkstra as a special case of the generic SSSP algorithm. Bellman–Ford lives here too; this unit only needs the non-negative case.
- [Lecture notes: MIT OCW 6.006 (Spring 2020) — Lecture 13: Dijkstra’s Algorithm](https://www.ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/d819e7f4568aced8d5b59e03db6c7b67_MIT6_006S20_lec13.pdf)
  Concise Dijkstra with a changeable priority queue. Use for: the implementation invariant that a deleted vertex already has its true distance, when all lengths are non-negative.
- [Lecture notes: MIT OCW 6.046J (Spring 2015) — Lecture 12: Greedy Algorithms and Minimum Spanning Tree](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/4a7fdddff3bc419c70bb470106a1663a_MIT6_046JS15_lec12.pdf)
  Use for: optimal substructure, the greedy-choice property, and the cut-and-paste proof of the cut property.

## Wisdom (Communities)

- The learner opted out of external community recommendations and prefers keeping this workspace self-contained. Do not propose forums, subreddits, or external groups unless asked.

## Gaps

- Union-find with path compression and union-by-rank is required for Kruskal on the slides, but it is not a standalone section of the local deck. Before the Kruskal lesson, add a verified primary source (for example Wayne’s union-find slides or Erickson’s notes) rather than inventing the amortized bound.
- Min-cost arborescences (Chu–Liu / Edmonds) are only sketched on the local slides. Use Kleinberg & Tardos §4.9 and Wayne’s Part II deck for the contraction proof before writing that lesson.
- Huffman coding and optimal caching are KT Ch. 4 topics that this deck does not teach as sections. Leave them in the Gaps until the learner adds them to the syllabus.
