"""Depth-first search, edge classification, and cycle detection.

Lesson 0004 exercise: Full-DFS with entry/exit clocks, tree/back/forward/cross
classification, and cycle detection via back edges, in O(|V| + |E|) time.
"""

from __future__ import annotations

from collections.abc import Hashable
from dataclasses import dataclass
from enum import StrEnum

from graphs.graph import Graph


class EdgeKind(StrEnum):
    """How Full-DFS classifies an edge, in the direction it was scanned."""

    TREE = "tree"
    BACK = "back"
    FORWARD = "forward"
    CROSS = "cross"


@dataclass(frozen=True)
class DFSResult[V: Hashable]:
    """Output of Full-DFS on an entire graph.

    Attributes:
        pre: Discovery time of each vertex. Clock starts at 0 and is assigned
            on entry, then incremented.
        post: Finishing time of each vertex. Assigned on exit, then incremented.
            Together, `pre` and `post` are exactly the set `{0, ..., 2|V|-1}`.
        parents: Discoverer of each vertex. Roots map to None.
        discovery: All vertices in increasing `pre` order.
        finish: All vertices in increasing `post` order.
        edges: Classification of each edge in the direction it was first
            classified. Directed graphs have one key per directed edge.
            Undirected graphs have one key per undirected edge, not both
            orientations.
    """

    pre: dict[V, int]
    post: dict[V, int]
    parents: dict[V, V | None]
    discovery: tuple[V, ...]
    finish: tuple[V, ...]
    edges: dict[tuple[V, V], EdgeKind]


def dfs[V: Hashable](graph: Graph[V]) -> DFSResult[V]:
    """Run Full-DFS on `graph`, classifying every edge.

    Seed order is the iteration order of `graph.vertices()`. Adjacency order
    is the iteration order of `graph.neighbors(u)`. Preserve both orders:
    do not sort them, and do not copy neighbors into a `set` before scanning.
    One test pins that order so it can check a specific classification.

    Clock starts at 0. On entry, set `pre[v] = clock` and increment. On exit,
    set `post[v] = clock` and increment. Every stamp in `{0, ..., 2|V|-1}`
    is used once, and `pre[v] < post[v]`.

    `parents` contains every vertex. Seeds map to None; every other vertex
    maps to the tail of the tree edge that discovered it.

    Directed edges use all four `EdgeKind` values. Undirected edges are only
    tree or back: skip the edge back to `parents[u]`, and do not classify a
    second look whose other end is already finished.

    The empty graph returns empty maps and empty tuples.
    """
    pre: dict[V, int] = {}
    post: dict[V, int] = {}
    parents: dict[V, V | None] = {}
    edges: dict[tuple[V, V], EdgeKind] = {}
    clock = 0

    # Three states; new, active and finished
    # new; neither in pre and post, active; in pre not in post, finished; in post
    def visit(u: V) -> None:
        nonlocal clock
        pre[u] = clock
        clock += 1
        for v in graph.neighbors(u):
            # undirected parent edge
            if not graph.directed and v == parents[u]:
                continue

            # tree edge
            if v not in pre and v not in post:
                parents[v] = u
                edges[(u, v)] = EdgeKind.TREE
                visit(v)

            # back edge
            elif v in pre and v not in post:
                edges[(u, v)] = EdgeKind.BACK

            # directed forward or cross-edge
            elif graph.directed:
                if pre[u] < pre[v]:
                    edges[(u, v)] = EdgeKind.FORWARD
                else:
                    edges[(u, v)] = EdgeKind.CROSS

        # finished event
        post[u] = clock
        clock += 1

    for seed in graph.vertices():
        if seed not in pre:
            parents[seed] = None
            visit(seed)

    # discovery looks entered values; so pre map
    # finish looks exited values; so post map
    discovery = tuple[V, ...](sorted(pre, key=lambda t: pre[t]))
    finish = tuple[V, ...](sorted(post, key=lambda t: post[t]))
    return DFSResult[V](
        pre=pre,
        post=post,
        parents=parents,
        discovery=discovery,
        finish=finish,
        edges=edges,
    )


def has_cycle[V: Hashable](graph: Graph[V]) -> bool:
    """Return True iff `graph` contains a cycle.

    Equivalent to Full-DFS recording at least one back edge. Holds for both
    directed and undirected graphs. A directed 2-cycle counts. The undirected
    edge back to a parent does not.
    """

    if EdgeKind.BACK in dfs(graph).edges.values():
        return True
    return False
