"""Core graph representation for simple undirected and directed graphs.

Lesson 0001 exercise: implement Graph and adjacency-matrix conversions from
first principles. All future lessons in src/graphs/ will build on this module.
"""

from __future__ import annotations

from collections.abc import Hashable


class Graph[V: Hashable]:
    """A simple graph G = (V, E) stored via an adjacency representation.

    Invariants:
    - Simple graph: no self-loops (u == v) and no duplicate parallel edges.
    - Isolated vertices (degree 0) are tracked explicitly in V.
    - Undirected edges {u, v} are stored symmetrically (v in adj[u] and u in adj[v]).
    - Directed edges (u, v) are stored from tail u to head v (v in adj[u]).
    """

    def __init__(self, *, directed: bool = False) -> None:
        """Initialize an empty graph (undirected by default)."""
        self._directed = directed
        self._adj: dict[V, set[V]] = {}

    @property
    def directed(self) -> bool:
        """Return True if the graph is directed, False if undirected."""
        return self._directed

    def add_vertex(self, v: V) -> None:
        """Add vertex v to the graph if it is not already present."""
        if v not in self._adj:
            self._adj[v] = set[V]()

    def add_edge(self, u: V, v: V) -> None:
        """Add edge (u, v) (or {u, v} if undirected), adding endpoints if needed.

        Raises:
            ValueError: If u == v (self-loops are forbidden in a simple graph).
        """
        if u == v:
            raise ValueError("self-loops are forbidden")
        self.add_vertex(u)
        self.add_vertex(v)
        # add is idempotent, so it won't cause parallel edges.
        self._adj[u].add(v)
        if not self.directed:
            self._adj[v].add(u)

    def has_edge(self, u: V, v: V) -> bool:
        """Return True if edge (u, v) exists in the graph, False otherwise."""
        return u in self._adj and v in self._adj[u]

    def neighbors(self, v: V) -> frozenset[V]:
        """Return an immutable view of v's (out-)neighbors.

        Raises:
            KeyError: If v is not a vertex in the graph.
        """
        if v not in self._adj:
            raise KeyError(f"vertex {v!r} is not in the graph")
        return frozenset[V](self._adj[v])

    def vertices(self) -> frozenset[V]:
        """Return an immutable view of all vertices in V."""
        return frozenset[V](self._adj)

    def vertex_count(self) -> int:
        """Return |V|, the number of vertices."""
        return len(self._adj)

    def __len__(self) -> int:
        """Return |V|, allowing len(graph)."""
        return self.vertex_count()

    def edge_count(self) -> int:
        """Return |E|, the number of unique edges.

        Remember: in an undirected graph, each edge appears in two adjacency sets.
        """
        count = 0
        for v in self._adj:
            count += len(self._adj[v])
        if self.directed:
            return count
        return count // 2

    def out_degree(self, v: V) -> int:
        """Return deg+(v) (equals deg(v) for undirected graphs).

        Raises:
            KeyError: If v is not a vertex in the graph.
        """
        if v not in self._adj:
            raise KeyError(f"vertex {v!r} is not in the graph")
        return len(self._adj[v])


    def in_degree(self, v: V) -> int:
        """Return deg-(v) (equals deg(v) for undirected graphs).

        Raises:
            KeyError: If v is not a vertex in the graph.
        """
        if v not in self._adj:
            raise KeyError(f"vertex {v!r} is not in the graph")
        deg = 0
        for vv in self._adj:
            if v in self._adj[vv]:
                deg += 1
        return deg

    def degree(self, v: V) -> int:
        """Return deg(v) if undirected; if directed, return in_degree(v) + out_degree(v)

        Raises:
            KeyError: If v is not a vertex in the graph.
        """
        if v not in self._adj:
            raise KeyError(f"vertex {v!r} is not in the graph")
        if self.directed:
            return self.in_degree(v) + self.out_degree(v)
        return self.out_degree(v)

    def transpose(self) -> Graph[V]:
        """Return G^T: same vertices V, with every edge direction reversed.

        For an undirected graph, returns a distinct copy with the same edges.
        """
        g = Graph[V](directed=self.directed)
        for v in self._adj:
            g.add_vertex(v)
        for u in self._adj:
            for v in self._adj[u]:
                g.add_edge(v, u)
        return g



def to_adjacency_matrix[V: Hashable](
    graph: Graph[V],
    order: list[V],
) -> list[list[int]]:
    """Build the n x n 0/1 adjacency matrix A for `graph` using vertex `order`.

    A[i][j] == 1 iff graph.has_edge(order[i], order[j]), else 0.

    Raises:
        ValueError: If `order` does not contain every vertex of `graph`
            exactly once (missing, extra, or duplicate vertices).
    """
    if len(graph) != len(order) or frozenset[V](order) != graph.vertices(): 
        raise ValueError(
            "order must contain each graph vertex exactly once "
            f"(got {order!r}, vertices={set[V](graph.vertices())!r})"
        )
    n = len(order)
    adjaceny_matrix = [[0] * n for _ in range(n)]
    vertex_index = {
        vertex: i
        for i, vertex in enumerate(order)
    }
    for i, u in enumerate[V](order):
        neighbors = graph.neighbors(u)
        for v in neighbors:
            j = vertex_index[v]
            adjaceny_matrix[i][j] = 1
    return adjaceny_matrix



def from_adjacency_matrix[V: Hashable](
    matrix: list[list[int]],
    vertices: list[V],
    *,
    directed: bool = False,
) -> Graph[V]:
    """Construct a simple Graph from an n x n 0/1 adjacency matrix.

    Raises:
        ValueError: If matrix is not square of size len(vertices), if vertices
            contains duplicates, if entries are not 0/1, if diagonal entries are
            non-zero (self-loops), or if an undirected matrix is not symmetric.
    """
    n = len(vertices)
    if n != len(set[V](vertices)):
        raise ValueError("vertices must not contain duplicates")
    if len(matrix) != n or any(len(row) != n for row in matrix):
        raise ValueError("matrix must be square of size len(vertices)")
    for i in range(n):
        for j in range(n):
            entry = matrix[i][j]
            if entry not in (0, 1):
                raise ValueError(f"matrix entries must be 0 or 1, got {entry!r}")
            if i == j and entry != 0:
                raise ValueError("diagonal must be zero (no self-loops)")
            if not directed and entry != matrix[j][i]:
                raise ValueError("undirected matrix must be symmetric")
    graph = Graph[V](directed=directed)
    for v in vertices:
        graph.add_vertex(v)
    for i in range(n):
        for j in range(n):
            if matrix[i][j] == 1:
                graph.add_edge(vertices[i], vertices[j])
    return graph
