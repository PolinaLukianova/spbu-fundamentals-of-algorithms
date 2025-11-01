from pathlib import Path
from collections import deque
from typing import Any
from abc import ABC, abstractmethod

import networkx as nx

from practicum_4.dfs import GraphTraversal
from src.plotting.graphs import plot_graph
from src.common import AnyNxGraph


class DfsViaLifoQueueWithPostvisit(GraphTraversal):
    def run(self, node: Any) -> None:
        G = self.G
        visited = set()
        processed = set()
        stack = deque([node])

        while stack:
            current = stack[-1]

            if current not in visited:
                visited.add(current)
                self.previsit(current)

            unvisited_neighbors = [n for n in G.neighbors(current) if n not in visited]
            if unvisited_neighbors:
                stack.append(unvisited_neighbors[0])
            else:
                if current not in processed:
                    self.postvisit(current)
                    processed.add(current)
                stack.pop()

class DfsViaLifoQueueWithPrinting(DfsViaLifoQueueWithPostvisit):
    def previsit(self, node: Any, **params) -> None:
        print(f"Previsit node {node}")

    def postvisit(self, node: Any, **params) -> None:
        print(f"Postvisit node {node}")


if __name__ == "__main__":
    # Load and plot the graph
    G = nx.read_edgelist(
        Path("practicum_4") / "simple_graph_10_nodes.edgelist",
        create_using=nx.Graph
    )
    # plot_graph(G)

    dfs = DfsViaLifoQueueWithPrinting(G)
    dfs.run(node="0")

