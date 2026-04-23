"""
Graph Generator - Generate random and structured graphs for testing.

This module provides functions to generate various types of graphs
for testing and demonstration purposes.
"""

import networkx as nx
import random
import math
from typing import List, Tuple, Dict, Optional
import logging

logger = logging.getLogger(__name__)


class GraphGenerator:
    """
    Generates various types of graphs for testing and demonstration.
    """
    
    @staticmethod
    def generate_random_graph(
        num_nodes: int,
        num_edges: int,
        weight_range: Tuple[float, float] = (1.0, 10.0),
        directed: bool = True,
        connected: bool = True
    ) -> 'GraphManager':
        """
        Generate a random graph with specified parameters.
        
        Args:
            num_nodes: Number of nodes
            num_edges: Number of edges
            weight_range: Range for edge weights (min, max)
            directed: Whether graph is directed
            connected: Whether graph should be connected
            
        Returns:
            GraphManager instance
        """
        from .graph_manager import GraphManager
        
        graph_manager = GraphManager(directed=directed)
        
        # Generate node names
        nodes = [f"node_{i}" for i in range(num_nodes)]
        
        # Add nodes with random positions
        for i, node in enumerate(nodes):
            graph_manager.add_node(node)
            # Generate random positions in a circle
            angle = 2 * math.pi * i / num_nodes
            radius = 100 + random.uniform(-20, 20)
            x = radius * math.cos(angle)
            y = radius * math.sin(angle)
            graph_manager.set_node_position(node, x, y)
            
        # Ensure connectivity if requested
        if connected and num_edges >= num_nodes - 1:
            # Create a spanning tree first
            for i in range(num_nodes - 1):
                u = nodes[i]
                v = nodes[i + 1]
                weight = random.uniform(*weight_range)
                graph_manager.add_edge(u, v, weight=weight)
                
            # Add remaining edges randomly
            remaining_edges = num_edges - (num_nodes - 1)
            max_possible_edges = num_nodes * (num_nodes - 1) if directed else num_nodes * (num_nodes - 1) // 2
            existing_edges = set()
            
            for u, v, _ in graph_manager.get_edges():
                existing_edges.add((u, v))
                
            for _ in range(min(remaining_edges, max_possible_edges - len(existing_edges))):
                u = random.choice(nodes)
                v = random.choice(nodes)
                
                if u != v and (u, v) not in existing_edges:
                    weight = random.uniform(*weight_range)
                    graph_manager.add_edge(u, v, weight=weight)
                    existing_edges.add((u, v))
        else:
            # Add edges randomly without connectivity constraint
            max_possible_edges = num_nodes * (num_nodes - 1) if directed else num_nodes * (num_nodes - 1) // 2
            actual_edges = min(num_edges, max_possible_edges)
            
            for _ in range(actual_edges):
                u = random.choice(nodes)
                v = random.choice(nodes)
                
                if u != v and not graph_manager.graph.has_edge(u, v):
                    weight = random.uniform(*weight_range)
                    graph_manager.add_edge(u, v, weight=weight)
                    
        # Set random source and target
        if num_nodes >= 2:
            source = random.choice(nodes)
            target = random.choice([n for n in nodes if n != source])
            graph_manager.set_source_target(source, target)
            
        logger.info(f"Generated random graph: {num_nodes} nodes, {num_edges} edges")
        return graph_manager
        
    @staticmethod
    def generate_grid_graph(
        rows: int,
        cols: int,
        weight_range: Tuple[float, float] = (1.0, 10.0),
        diagonal_edges: bool = False
    ) -> 'GraphManager':
        """
        Generate a grid graph.
        
        Args:
            rows: Number of rows
            cols: Number of columns
            weight_range: Range for edge weights
            diagonal_edges: Whether to include diagonal edges
            
        Returns:
            GraphManager instance
        """
        from .graph_manager import GraphManager
        
        graph_manager = GraphManager(directed=True)
        
        # Add nodes
        for i in range(rows):
            for j in range(cols):
                node = f"({i},{j})"
                graph_manager.add_node(node)
                graph_manager.set_node_position(node, j * 50, i * 50)
                
        # Add edges
        for i in range(rows):
            for j in range(cols):
                current_node = f"({i},{j})"
                
                # Right edge
                if j < cols - 1:
                    right_node = f"({i},{j+1})"
                    weight = random.uniform(*weight_range)
                    graph_manager.add_edge(current_node, right_node, weight=weight)
                    
                # Down edge
                if i < rows - 1:
                    down_node = f"({i+1},{j})"
                    weight = random.uniform(*weight_range)
                    graph_manager.add_edge(current_node, down_node, weight=weight)
                    
                # Diagonal edges
                if diagonal_edges:
                    if j < cols - 1 and i < rows - 1:
                        diag_node = f"({i+1},{j+1})"
                        weight = random.uniform(*weight_range) * 1.4  # Slightly longer
                        graph_manager.add_edge(current_node, diag_node, weight=weight)
                        
        # Set source and target (corners)
        source = "(0,0)"
        target = f"({rows-1},{cols-1})"
        graph_manager.set_source_target(source, target)
        
        logger.info(f"Generated grid graph: {rows}x{cols}")
        return graph_manager
        
    @staticmethod
    def generate_complete_graph(
        num_nodes: int,
        weight_range: Tuple[float, float] = (1.0, 10.0),
        directed: bool = False
    ) -> 'GraphManager':
        """
        Generate a complete graph (every node connected to every other node).
        
        Args:
            num_nodes: Number of nodes
            weight_range: Range for edge weights
            directed: Whether graph is directed
            
        Returns:
            GraphManager instance
        """
        from .graph_manager import GraphManager
        
        graph_manager = GraphManager(directed=directed)
        
        # Add nodes
        nodes = [f"node_{i}" for i in range(num_nodes)]
        for i, node in enumerate(nodes):
            graph_manager.add_node(node)
            # Arrange nodes in a circle
            angle = 2 * math.pi * i / num_nodes
            radius = 100
            x = radius * math.cos(angle)
            y = radius * math.sin(angle)
            graph_manager.set_node_position(node, x, y)
            
        # Add all possible edges
        for i, u in enumerate(nodes):
            for j, v in enumerate(nodes):
                if u != v and (directed or i < j):  # Avoid self-loops and duplicates in undirected
                    weight = random.uniform(*weight_range)
                    graph_manager.add_edge(u, v, weight=weight)
                    
        # Set source and target
        if num_nodes >= 2:
            graph_manager.set_source_target(nodes[0], nodes[-1])
            
        logger.info(f"Generated complete graph: {num_nodes} nodes")
        return graph_manager
        
    @staticmethod
    def generate_tree_graph(
        num_nodes: int,
        branching_factor: int = 2,
        weight_range: Tuple[float, float] = (1.0, 10.0)
    ) -> 'GraphManager':
        """
        Generate a tree graph.
        
        Args:
            num_nodes: Number of nodes
            branching_factor: Average number of children per node
            weight_range: Range for edge weights
            
        Returns:
            GraphManager instance
        """
        from .graph_manager import GraphManager
        
        graph_manager = GraphManager(directed=True)
        
        if num_nodes == 0:
            return graph_manager
            
        # Add root node
        nodes = ["root"]
        graph_manager.add_node("root")
        graph_manager.set_node_position("root", 0, 0)
        
        # Add remaining nodes level by level
        current_level = ["root"]
        node_counter = 1
        
        while node_counter < num_nodes and current_level:
            next_level = []
            
            for parent in current_level:
                # Determine number of children for this parent
                remaining_nodes = num_nodes - node_counter
                max_children = min(branching_factor, remaining_nodes)
                num_children = random.randint(0, max_children)
                
                for _ in range(num_children):
                    if node_counter >= num_nodes:
                        break
                        
                    child = f"node_{node_counter}"
                    graph_manager.add_node(child)
                    
                    # Position child below parent
                    parent_pos = graph_manager.get_node_position(parent)
                    if parent_pos:
                        x = parent_pos[0] + random.uniform(-50, 50)
                        y = parent_pos[1] + 50
                        graph_manager.set_node_position(child, x, y)
                        
                    # Add edge
                    weight = random.uniform(*weight_range)
                    graph_manager.add_edge(parent, child, weight=weight)
                    
                    next_level.append(child)
                    node_counter += 1
                    
            current_level = next_level
            
        # Set source and target (root and a leaf)
        graph_manager.set_source_target("root", f"node_{num_nodes-1}")
        
        logger.info(f"Generated tree graph: {num_nodes} nodes")
        return graph_manager
        
    @staticmethod
    def generate_scale_free_graph(
        num_nodes: int,
        num_edges: int,
        weight_range: Tuple[float, float] = (1.0, 10.0)
    ) -> 'GraphManager':
        """
        Generate a scale-free (Barabási-Albert) graph.
        
        Args:
            num_nodes: Number of nodes
            num_edges: Number of edges to attach from a new node to existing nodes
            weight_range: Range for edge weights
            
        Returns:
            GraphManager instance
        """
        from .graph_manager import GraphManager
        
        # Use NetworkX to generate scale-free graph
        nx_graph = nx.barabasi_albert_graph(num_nodes, num_edges)
        
        graph_manager = GraphManager(directed=False)
        
        # Add nodes with positions
        for i, node in enumerate(nx_graph.nodes()):
            node_name = f"node_{node}"
            graph_manager.add_node(node_name)
            
            # Arrange in a circle with some randomness
            angle = 2 * math.pi * i / num_nodes + random.uniform(-0.5, 0.5)
            radius = 100 + random.uniform(-20, 20)
            x = radius * math.cos(angle)
            y = radius * math.sin(angle)
            graph_manager.set_node_position(node_name, x, y)
            
        # Add edges with random weights
        for u, v in nx_graph.edges():
            u_name = f"node_{u}"
            v_name = f"node_{v}"
            weight = random.uniform(*weight_range)
            graph_manager.add_edge(u_name, v_name, weight=weight)
            
        # Set source and target
        if num_nodes >= 2:
            source = "node_0"
            target = f"node_{num_nodes-1}"
            graph_manager.set_source_target(source, target)
            
        logger.info(f"Generated scale-free graph: {num_nodes} nodes")
        return graph_manager
        
    @staticmethod
    def generate_road_network_graph(
        num_intersections: int,
        avg_connections: int = 3,
        weight_range: Tuple[float, float] = (1.0, 20.0)
    ) -> 'GraphManager':
        """
        Generate a road network-like graph.
        
        Args:
            num_intersections: Number of intersections (nodes)
            avg_connections: Average number of connections per intersection
            weight_range: Range for edge weights (representing road lengths)
            
        Returns:
            GraphManager instance
        """
        from .graph_manager import GraphManager
        
        graph_manager = GraphManager(directed=False)
        
        # Add intersections
        for i in range(num_intersections):
            intersection = f"intersection_{i}"
            graph_manager.add_node(intersection)
            
            # Position intersections in a more realistic pattern
            x = random.uniform(0, 200)
            y = random.uniform(0, 200)
            graph_manager.set_node_position(intersection, x, y)
            
        # Connect intersections based on proximity and random chance
        intersections = list(graph_manager.get_nodes())
        
        for i, intersection in enumerate(intersections):
            # Find nearby intersections
            current_pos = graph_manager.get_node_position(intersection)
            if not current_pos:
                continue
                
            nearby = []
            for j, other in enumerate(intersections):
                if i != j:
                    other_pos = graph_manager.get_node_position(other)
                    if other_pos:
                        distance = math.sqrt((current_pos[0] - other_pos[0])**2 + 
                                           (current_pos[1] - other_pos[1])**2)
                        nearby.append((distance, other))
                        
            # Sort by distance and connect to closest ones
            nearby.sort()
            num_connections = min(avg_connections, len(nearby))
            
            for _, other in nearby[:num_connections]:
                if not graph_manager.graph.has_edge(intersection, other):
                    weight = random.uniform(*weight_range)
                    graph_manager.add_edge(intersection, other, weight=weight)
                    
        # Set source and target
        if num_intersections >= 2:
            graph_manager.set_source_target(intersections[0], intersections[-1])
            
        logger.info(f"Generated road network: {num_intersections} intersections")
        return graph_manager
