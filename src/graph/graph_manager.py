"""
Graph Manager - Core graph data structure and operations.

This module provides the main GraphManager class that handles
graph creation, manipulation, and basic operations.
"""

import networkx as nx
import json
import pandas as pd
from typing import Dict, List, Tuple, Optional, Any
import logging

logger = logging.getLogger(__name__)


class GraphManager:
    """
    Manages graph data structure and provides operations for path optimization.
    """

    # =====================================================================
    # INITIALIZATION
    # =====================================================================

    def __init__(self, directed: bool = True):
        self.directed = directed
        self.graph = nx.DiGraph() if directed else nx.Graph()
        self.node_positions = {}
        self.source_node = None
        self.target_node = None

    # =====================================================================
    # BASIC GRAPH OPS
    # =====================================================================

    def add_node(self, node: str, **attributes) -> None:
        self.graph.add_node(node, **attributes)

    def add_edge(self, u: str, v: str, weight: float = 1.0, **attributes) -> None:
        self.graph.add_edge(u, v, weight=weight, **attributes)

    def remove_node(self, node: str) -> None:
        if node in self.graph:
            self.graph.remove_node(node)
            self.node_positions.pop(node, None)
            if self.source_node == node:
                self.source_node = None
            if self.target_node == node:
                self.target_node = None

    def remove_edge(self, u: str, v: str) -> None:
        if self.graph.has_edge(u, v):
            self.graph.remove_edge(u, v)

    def get_nodes(self) -> List[str]:
        return list(self.graph.nodes())

    def get_edges(self) -> List[Tuple[str, str, Dict]]:
        return list(self.graph.edges(data=True))

    def get_neighbors(self, node: str) -> List[str]:
        return list(self.graph.neighbors(node))

    def get_edge_weight(self, u: str, v: str) -> Optional[float]:
        if self.graph.has_edge(u, v):
            return self.graph[u][v].get("weight", 1.0)
        return None

    def set_node_position(self, node: str, x: float, y: float) -> None:
        self.node_positions[node] = (x, y)

    def get_node_position(self, node: str) -> Optional[Tuple[float, float]]:
        return self.node_positions.get(node)

    # =====================================================================
    # SOURCE / TARGET
    # =====================================================================

    def set_source_target(self, source: str, target: str) -> None:
        if source in self.graph and target in self.graph:
            self.source_node = source
            self.target_node = target
        else:
            raise ValueError("Source or target node not in graph")

    def get_source_target(self) -> Tuple[Optional[str], Optional[str]]:
        return self.source_node, self.target_node

    # =====================================================================
    # GRAPH PROPERTIES
    # =====================================================================

    def is_connected(self) -> bool:
        if len(self.graph) == 0:
            return False
        if len(self.graph) == 1:
            return True
        if self.directed:
            return nx.is_weakly_connected(self.graph)
        return nx.is_connected(self.graph)

    def has_negative_weights(self) -> bool:
        return any(data.get("weight", 1.0) < 0 for u, v, data in self.graph.edges(data=True))

    def get_graph_info(self) -> Dict[str, Any]:
        return {
            "num_nodes": self.graph.number_of_nodes(),
            "num_edges": self.graph.number_of_edges(),
            "is_directed": self.directed,
            "is_connected": self.is_connected(),
            "has_negative_weights": self.has_negative_weights(),
            "source_node": self.source_node,
            "target_node": self.target_node,
            "density": nx.density(self.graph),
        }

    # =====================================================================
    # EXPORT → JSON
    # =====================================================================

    def export_to_json(self, filepath: str) -> None:
        data = {
            "directed": self.directed,
            "nodes": list(self.graph.nodes(data=True)),
            "edges": list(self.graph.edges(data=True)),
            "node_positions": self.node_positions,
            "source_node": self.source_node,
            "target_node": self.target_node,
        }
        with open(filepath, "w") as f:
            json.dump(data, f, indent=2)

    # =====================================================================
    # UNIVERSAL IMPORT FROM JSON  (MAIN FIX!)
    # =====================================================================

    def import_from_json(self, filepath: str) -> None:
        """
        Universal JSON importer.
        Supports ALL formats:
        - native: [["A",{}], ["B",{}]]
        - simple: ["A","B"]
        - dict nodes: [{"id":"A"}, ...]
        - edges: [["A","B",5]], ["A","B"], dict edges
        """

        with open(filepath, "r", encoding="utf-8-sig") as f:
            data = json.load(f)

        # ---------------- GRAPH RESET ----------------
        self.directed = data.get("directed", True)
        self.graph = nx.DiGraph() if self.directed else nx.Graph()
        self.node_positions = data.get("node_positions", {})
        self.source_node = data.get("source_node")
        self.target_node = data.get("target_node")

        # ---------------- NODE NORMALIZATION ----------------
        raw_nodes = data.get("nodes", [])
        normalized_nodes = []

        # Format A → [["A",{}], ...]
        if len(raw_nodes) > 0 and isinstance(raw_nodes[0], list):
            normalized_nodes = raw_nodes

        # Format B → ["A","B","C"]
        elif len(raw_nodes) > 0 and isinstance(raw_nodes[0], str):
            normalized_nodes = [[n, {}] for n in raw_nodes]

        # Format C → [{"id":"A","color":"red"}]
        elif len(raw_nodes) > 0 and isinstance(raw_nodes[0], dict):
            for nd in raw_nodes:
                node_id = nd.get("id")
                attrs = {k: v for k, v in nd.items() if k != "id"}
                normalized_nodes.append([node_id, attrs])

        for node, attrs in normalized_nodes:
            self.graph.add_node(node, **attrs)

        # ---------------- EDGE NORMALIZATION ----------------
        raw_edges = data.get("edges", [])
        normalized_edges = []

        for e in raw_edges:

            # Format A → ["A","B",{"weight":5}]
            if isinstance(e, list) and len(e) == 3 and isinstance(e[2], dict):
                normalized_edges.append(e)

            # Format B → ["A","B"] (no weight)
            elif isinstance(e, list) and len(e) == 2:
                normalized_edges.append([e[0], e[1], {"weight": 1.0}])

            # Format C → ["A","B",5]
            elif isinstance(e, list) and len(e) == 3 and isinstance(e[2], (int, float)):
                normalized_edges.append([e[0], e[1], {"weight": float(e[2])}])

            # Format D → {"source":"A","target":"B","weight":7}
            elif isinstance(e, dict):
                normalized_edges.append([
                    e.get("source"),
                    e.get("target"),
                    {"weight": float(e.get("weight", 1.0))}
                ])

        for u, v, attrs in normalized_edges:
            self.graph.add_edge(u, v, **attrs)

        logger.info(f"Imported graph (universal) from {filepath}")

    # =====================================================================
    # CSV IMPORT / EXPORT
    # =====================================================================

    def export_to_csv(self, nodes_file: str, edges_file: str) -> None:
        nodes_data = []
        for node in self.graph.nodes():
            pos = self.node_positions.get(node, (0, 0))
            nodes_data.append({
                "node": node,
                "x": pos[0],
                "y": pos[1],
                "is_source": node == self.source_node,
                "is_target": node == self.target_node,
            })
        pd.DataFrame(nodes_data).to_csv(nodes_file, index=False)

        edges_data = []
        for u, v, data in self.graph.edges(data=True):
            edges_data.append({
                "source": u,
                "target": v,
                "weight": data.get("weight", 1.0),
            })
        pd.DataFrame(edges_data).to_csv(edges_file, index=False)

    def import_from_csv(self, nodes_file: str, edges_file: str) -> None:
        nodes_df = pd.read_csv(nodes_file)
        for _, row in nodes_df.iterrows():
            self.add_node(row["node"])
            self.set_node_position(row["node"], row["x"], row["y"])
            if row.get("is_source", False):
                self.source_node = row["node"]
            if row.get("is_target", False):
                self.target_node = row["node"]

        edges_df = pd.read_csv(edges_file)
        for _, row in edges_df.iterrows():
            self.add_edge(row["source"], row["target"], row["weight"])

    # =====================================================================
    # CLEAR
    # =====================================================================

    def clear(self) -> None:
        self.graph.clear()
        self.node_positions.clear()
        self.source_node = None
        self.target_node = None
        logger.info("Graph cleared")
