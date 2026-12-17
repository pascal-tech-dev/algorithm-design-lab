"""Graph representations and algorithms."""

from graphs.bfs import BFSResult, bfs, reconstruct_path, shortest_path
from graphs.components import BipartiteResult, bipartite_check, connected_components
from graphs.dfs import DFSResult, EdgeKind, dfs, has_cycle
from graphs.graph import Graph, from_adjacency_matrix, to_adjacency_matrix

__all__ = [
    "BFSResult",
    "BipartiteResult",
    "DFSResult",
    "EdgeKind",
    "Graph",
    "bipartite_check",
    "bfs",
    "connected_components",
    "dfs",
    "from_adjacency_matrix",
    "has_cycle",
    "reconstruct_path",
    "shortest_path",
    "to_adjacency_matrix",
]
