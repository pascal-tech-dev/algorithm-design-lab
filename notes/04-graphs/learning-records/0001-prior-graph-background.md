# Prior Graph Background and Practice Style

The learner has previously seen BFS, DFS, and trees, and is comfortable with Python 3.13 (`dict`, `list`, `set`, `pytest`, type annotations as seen in `src/stable_matching/`), but is rusty on implementing graph algorithms cleanly from scratch.

## Evidence
- Self-reported during initial setup (`rusty` on BFS/DFS/trees; `code_heavy` practice preference).
- Existing workspace implementation in `src/stable_matching/stable_matching.py` shows comfort with Python typing, comprehensions, complexity refactoring (`O(n^2)` rank maps vs `list.index`), and parametrized `pytest` tests.

## Implications
- Skip introductory Python syntax and toy "what is a dictionary?" explanations.
- Move directly into formal graph definitions, representation trade-offs, and hands-on `src/graphs/` implementation backed by `pytest`, rebuilding traversal and directed-graph intuition through deliberate coding rather than passive reading.
