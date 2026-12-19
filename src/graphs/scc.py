"""Strongly connected components and the condensation DAG.

Lesson 0006 exercise: Kosaraju's two-pass search, then the condensation.
Both run in O(|V| + |E|) on a directed graph.
"""

from __future__ import annotations

from collections.abc import Hashable

from graphs.graph import Graph


def strongly_connected_components[V: Hashable](
    graph: Graph[V],
) -> list[frozenset[V]]:
    """Partition `graph` into strongly connected components.

    Raise ValueError if `graph` is undirected. Strong connectivity is a
    property of a directed graph.

    Kosaraju, in the order this lab uses:
    1. `finish = dfs(graph).finish` is increasing exit order.
    2. Search `graph.transpose()`, starting seeds in reverse `finish`
       order. `dfs(transpose)` seeds in `vertices()` order, which is the
       wrong order, so write this sweep directly.
    3. Each search in step 2 reaches exactly one component.

    Return the components in the order step 2 discovers them. That order
    is a topological order of the condensation. The empty digraph returns
    []. A DAG returns one singleton per vertex.
    """
    raise NotImplementedError


def condensation[V: Hashable](graph: Graph[V]) -> Graph[frozenset[V]]:
    """Return the condensation of `graph`: one vertex per strong component.

    Raise ValueError if `graph` is undirected.

    Each component is a frozenset, which is hashable, so it can be a
    vertex. Add a directed edge from component A to component B when
    A != B and `graph` has an edge from some vertex of A to some vertex
    of B. `Graph` is simple, so parallel edges collapse and there are no
    self-loops. The result is a DAG.

    The empty digraph returns an empty directed graph.
    """
    raise NotImplementedError
