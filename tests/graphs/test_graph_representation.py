"""Tests for Lesson 0001: Graph fundamentals and representations."""

import pytest

from graphs.graph import Graph, from_adjacency_matrix, to_adjacency_matrix


class TestUndirectedGraph:
    def test_empty_graph(self) -> None:
        g: Graph[str] = Graph()
        assert g.directed is False
        assert len(g) == 0
        assert g.vertex_count() == 0
        assert g.edge_count() == 0
        assert g.vertices() == frozenset()

    def test_isolated_vertices_are_preserved(self) -> None:
        g: Graph[str] = Graph()
        g.add_vertex("A")
        g.add_vertex("B")
        g.add_vertex("A")  # idempotent

        assert g.vertices() == frozenset({"A", "B"})
        assert g.vertex_count() == 2
        assert g.edge_count() == 0
        assert g.neighbors("A") == frozenset()
        assert g.degree("A") == 0

    def test_add_edge_is_symmetric_and_auto_adds_vertices(self) -> None:
        g: Graph[str] = Graph()
        g.add_edge("A", "B")
        g.add_edge("A", "C")
        g.add_edge("B", "C")
        g.add_vertex("D")

        assert g.vertex_count() == 4
        assert g.edge_count() == 3
        assert g.has_edge("A", "B") is True
        assert g.has_edge("B", "A") is True
        assert g.has_edge("A", "D") is False
        assert g.has_edge("A", "Z") is False
        assert g.neighbors("A") == frozenset({"B", "C"})
        assert g.neighbors("D") == frozenset()

    def test_duplicate_undirected_edges_are_ignored(self) -> None:
        g: Graph[int] = Graph()
        g.add_edge(1, 2)
        g.add_edge(2, 1)
        g.add_edge(1, 2)

        assert g.edge_count() == 1
        assert g.degree(1) == 1
        assert g.degree(2) == 1

    def test_self_loop_raises_value_error(self) -> None:
        g: Graph[str] = Graph()
        with pytest.raises(ValueError):
            g.add_edge("A", "A")

    def test_handshaking_lemma(self) -> None:
        g: Graph[int] = Graph()
        edges = [(1, 2), (1, 3), (2, 3), (2, 4), (4, 5)]
        for u, v in edges:
            g.add_edge(u, v)
        g.add_vertex(6)

        total_degree = sum(g.degree(v) for v in g.vertices())
        assert total_degree == 2 * g.edge_count()
        for v in g.vertices():
            assert g.in_degree(v) == g.out_degree(v) == g.degree(v)

    def test_missing_vertex_queries_raise_key_error(self) -> None:
        g: Graph[str] = Graph()
        g.add_vertex("A")

        for fn in (g.neighbors, g.degree, g.in_degree, g.out_degree):
            with pytest.raises(KeyError):
                fn("MISSING")


class TestDirectedGraph:
    def test_directed_edge_asymmetry_and_degrees(self) -> None:
        g: Graph[str] = Graph(directed=True)
        g.add_edge("A", "B")
        g.add_edge("A", "C")
        g.add_edge("B", "C")
        g.add_edge("C", "A")  # reverse of (A, C) is a distinct edge
        g.add_vertex("D")

        assert g.directed is True
        assert g.vertex_count() == 4
        assert g.edge_count() == 4

        assert g.has_edge("A", "B") is True
        assert g.has_edge("B", "A") is False
        assert g.has_edge("A", "C") is True
        assert g.has_edge("C", "A") is True

        assert g.out_degree("A") == 2
        assert g.in_degree("A") == 1
        assert g.degree("A") == 3

        assert g.out_degree("C") == 1
        assert g.in_degree("C") == 2

        assert g.out_degree("D") == 0
        assert g.in_degree("D") == 0

        # Directed handshaking identity: sum(out_deg) == sum(in_deg) == |E|
        assert sum(g.out_degree(v) for v in g.vertices()) == g.edge_count()
        assert sum(g.in_degree(v) for v in g.vertices()) == g.edge_count()

    def test_directed_duplicate_edge_and_self_loop(self) -> None:
        g: Graph[str] = Graph(directed=True)
        g.add_edge("A", "B")
        g.add_edge("A", "B")
        assert g.edge_count() == 1

        with pytest.raises(ValueError):
            g.add_edge("A", "A")

    def test_transpose_reverses_directed_edges_and_keeps_isolated(self) -> None:
        g: Graph[str] = Graph(directed=True)
        g.add_edge("A", "B")
        g.add_edge("B", "C")
        g.add_vertex("D")

        gt = g.transpose()
        assert gt.directed is True
        assert gt.vertices() == frozenset({"A", "B", "C", "D"})
        assert gt.edge_count() == 2
        assert gt.has_edge("B", "A") is True
        assert gt.has_edge("A", "B") is False
        assert gt.has_edge("C", "B") is True
        assert gt.has_edge("B", "C") is False

        # Mutating transpose must not mutate original
        gt.add_edge("D", "A")
        assert g.has_edge("D", "A") is False


class TestAdjacencyMatrixConversions:
    def test_undirected_round_trip(self) -> None:
        g: Graph[str] = Graph()
        g.add_edge("A", "B")
        g.add_edge("A", "C")
        g.add_edge("B", "C")
        g.add_vertex("D")

        order = ["A", "B", "C", "D"]
        expected = [
            [0, 1, 1, 0],
            [1, 0, 1, 0],
            [1, 1, 0, 0],
            [0, 0, 0, 0],
        ]
        matrix = to_adjacency_matrix(g, order)
        assert matrix == expected

        rebuilt = from_adjacency_matrix(matrix, order, directed=False)
        assert rebuilt.directed is False
        assert rebuilt.vertices() == g.vertices()
        assert rebuilt.edge_count() == g.edge_count()
        for u in order:
            assert rebuilt.neighbors(u) == g.neighbors(u)

    def test_directed_round_trip(self) -> None:
        g: Graph[str] = Graph(directed=True)
        g.add_edge("A", "B")
        g.add_edge("C", "A")
        g.add_vertex("D")

        order = ["A", "B", "C", "D"]
        expected = [
            [0, 1, 0, 0],
            [0, 0, 0, 0],
            [1, 0, 0, 0],
            [0, 0, 0, 0],
        ]
        matrix = to_adjacency_matrix(g, order)
        assert matrix == expected

        rebuilt = from_adjacency_matrix(matrix, order, directed=True)
        assert rebuilt.directed is True
        assert rebuilt.edge_count() == 2
        assert rebuilt.has_edge("A", "B") is True
        assert rebuilt.has_edge("B", "A") is False
        assert rebuilt.has_edge("C", "A") is True

    def test_to_matrix_rejects_mismatched_order(self) -> None:
        g: Graph[str] = Graph()
        g.add_edge("A", "B")

        with pytest.raises(ValueError):
            to_adjacency_matrix(g, ["A"])  # missing B
        with pytest.raises(ValueError):
            to_adjacency_matrix(g, ["A", "B", "C"])  # extra C
        with pytest.raises(ValueError):
            to_adjacency_matrix(g, ["A", "A"])  # duplicate

    def test_from_matrix_validation(self) -> None:
        # Non-square
        with pytest.raises(ValueError):
            from_adjacency_matrix([[0, 1]], ["A", "B"])

        # Self-loop on diagonal
        with pytest.raises(ValueError):
            from_adjacency_matrix([[1, 0], [0, 0]], ["A", "B"], directed=True)

        # Asymmetric matrix for undirected graph
        with pytest.raises(ValueError):
            from_adjacency_matrix([[0, 1], [0, 0]], ["A", "B"], directed=False)

        # Non-binary entry
        with pytest.raises(ValueError):
            from_adjacency_matrix([[0, 2], [2, 0]], ["A", "B"], directed=False)

        # Duplicate vertex labels
        with pytest.raises(ValueError):
            from_adjacency_matrix([[0, 0], [0, 0]], ["A", "A"], directed=False)
