"""Connected components and bipartiteness testing for undirected graphs.

Lesson 0003 exercise: Full-BFS component partitioning and BFS 2-coloring
with an optional odd-cycle witness, all in O(|V| + |E|) time.
"""

from __future__ import annotations

from collections import deque
from collections.abc import Hashable
from dataclasses import dataclass

from graphs.bfs import bfs
from graphs.graph import Graph


@dataclass(frozen=True)
class BipartiteResult[V: Hashable]:
    """Outcome of a bipartiteness check on an undirected graph.

    Attributes:
        is_bipartite: True iff the graph admits a proper 2-coloring.
        colors: Map from every vertex to 0 or 1 when bipartite; else None.
        odd_cycle: A simple odd-length cycle (as a vertex list) when not
            bipartite; else None. The list should not repeat the first vertex
            at the end (tests accept either convention).
    """

    is_bipartite: bool
    colors: dict[V, int] | None
    odd_cycle: list[V] | None


def connected_components[V: Hashable](graph: Graph[V]) -> list[frozenset[V]]:
    """Return the connected components of an undirected graph.

    Uses Full-BFS (or Full-DFS): each unvisited seed starts a new component.
    Component order and internal vertex order are unspecified.

    Raises:
        ValueError: If `graph` is directed.
    """
    if graph.directed:
        raise ValueError("error")

    visited: set[V] = set[V]()
    components: list[frozenset[V]] = []
    for seed in graph.vertices():
        if seed in visited:
            continue
        bfs_result = bfs(graph, seed)
        component = frozenset[V](bfs_result.order)
        visited.update(component)
        components.append(component)
    return components


def bipartite_check[V: Hashable](graph: Graph[V]) -> BipartiteResult[V]:
    """Decide whether an undirected graph is bipartite.

    If bipartite, returns a complete 2-coloring (`colors[v] in {0, 1}`).
    If not, returns a simple odd cycle as a witness (`odd_cycle`).

    Raises:
        ValueError: If `graph` is directed.
    """
    if graph.directed:
        raise ValueError("graph must be undirected")

    colors: dict[V | int] = {}
    parents: dict[V | V, None] = {}
    for seed in graph.vertices():
        # already colored from an earlier seed; its component is done.
        if seed in colors:
            continue
        colors[seed] = 0
        parents[seed] = None
        q: deque[V] = deque[V]([seed])
        while q:
            u = q.popleft()
            for v in graph.neighbors(u):
                # not colored yet
                if v not in colors:
                    colors[v] = 1 - colors[u]
                    parents[v] = u
                    q.append(v)
                # same color; conflict detected, check for odd cycles
                elif colors[u] == colors[v]:
                    return BipartiteResult(
                        is_bipartite=False,
                        colors=None,
                        odd_cycle=odd_cycle_from(parents, u, v),
                    )
                # different colors, so continue
                else:
                    continue
    return BipartiteResult[V](is_bipartite=True, colors=colors, odd_cycle=None)


def odd_cycle_from[V: Hashable](
    parents: dict[V | V, None], x: V, y: V
) -> list[V] | None:
    """Return the odd cycle closed by the conflict edge {x, y}.
    `parents` is the BFS tree for this component (`parents[seed] is None`).
    The cycle is `x` up to the lowest common ancestor, then down to `y`.
    The first vertex is not repeated at the end.
    """
    x_path = []
    pointer: V | None = x
    while pointer is not None:
        x_path.append(pointer)
        pointer = parents[pointer]

    on_path = set[V](x_path)
    y_path = []
    pointer = y
    while pointer not in on_path:
        y_path.append(pointer)
        pointer = parents[pointer]

    # least common ancestor
    lca = pointer
    return x_path[: x_path.index(lca) + 1] + y_path[::-1]
