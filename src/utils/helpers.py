"""
Helper functions and utilities.

This module provides utility functions used throughout the application.
"""

import time
import math
from typing import List, Dict, Any, Optional, Tuple
import logging

logger = logging.getLogger(__name__)


def format_time(seconds: float) -> str:
    """
    Format time duration in a human-readable format.
    
    Args:
        seconds: Time duration in seconds
        
    Returns:
        Formatted time string
    """
    if seconds < 0.001:
        return f"{seconds * 1000000:.1f} μs"
    elif seconds < 1.0:
        return f"{seconds * 1000:.1f} ms"
    elif seconds < 60.0:
        return f"{seconds:.3f} s"
    else:
        minutes = int(seconds // 60)
        remaining_seconds = seconds % 60
        return f"{minutes}m {remaining_seconds:.1f}s"


def format_memory(bytes_value: int) -> str:
    """
    Format memory usage in a human-readable format.
    
    Args:
        bytes_value: Memory usage in bytes
        
    Returns:
        Formatted memory string
    """
    if bytes_value < 1024:
        return f"{bytes_value} B"
    elif bytes_value < 1024 * 1024:
        return f"{bytes_value / 1024:.1f} KB"
    elif bytes_value < 1024 * 1024 * 1024:
        return f"{bytes_value / (1024 * 1024):.1f} MB"
    else:
        return f"{bytes_value / (1024 * 1024 * 1024):.1f} GB"


def calculate_euclidean_distance(pos1: Tuple[float, float], pos2: Tuple[float, float]) -> float:
    """
    Calculate Euclidean distance between two points.
    
    Args:
        pos1: First position (x, y)
        pos2: Second position (x, y)
        
    Returns:
        Euclidean distance
    """
    return math.sqrt((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2)


def calculate_manhattan_distance(pos1: Tuple[float, float], pos2: Tuple[float, float]) -> float:
    """
    Calculate Manhattan distance between two points.
    
    Args:
        pos1: First position (x, y)
        pos2: Second position (x, y)
        
    Returns:
        Manhattan distance
    """
    return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])


def validate_node_name(node_name: str) -> bool:
    """
    Validate node name format.
    
    Args:
        node_name: Node name to validate
        
    Returns:
        True if valid, False otherwise
    """
    if not node_name or not isinstance(node_name, str):
        return False
        
    # Check length
    if len(node_name) == 0 or len(node_name) > 50:
        return False
        
    # Check for valid characters (alphanumeric, underscore, hyphen)
    if not node_name.replace('_', '').replace('-', '').isalnum():
        return False
        
    return True


def validate_edge_weight(weight: float) -> bool:
    """
    Validate edge weight value.
    
    Args:
        weight: Edge weight to validate
        
    Returns:
        True if valid, False otherwise
    """
    if not isinstance(weight, (int, float)):
        return False
        
    # Check for valid range
    if weight < 0 or weight > 10000:
        return False
        
    # Check for NaN or infinity
    if math.isnan(weight) or math.isinf(weight):
        return False
        
    return True


def generate_node_positions(num_nodes: int, layout_type: str = "circular") -> Dict[str, Tuple[float, float]]:
    """
    Generate node positions for visualization.
    
    Args:
        num_nodes: Number of nodes
        layout_type: Layout type ("circular", "grid", "random")
        
    Returns:
        Dictionary mapping node names to positions
    """
    positions = {}
    
    if layout_type == "circular":
        radius = 100
        for i in range(num_nodes):
            angle = 2 * math.pi * i / num_nodes
            x = radius * math.cos(angle)
            y = radius * math.sin(angle)
            positions[f"node_{i}"] = (x, y)
            
    elif layout_type == "grid":
        cols = int(math.ceil(math.sqrt(num_nodes)))
        rows = int(math.ceil(num_nodes / cols))
        
        for i in range(num_nodes):
            row = i // cols
            col = i % cols
            x = col * 50
            y = row * 50
            positions[f"node_{i}"] = (x, y)
            
    elif layout_type == "random":
        import random
        for i in range(num_nodes):
            x = random.uniform(-100, 100)
            y = random.uniform(-100, 100)
            positions[f"node_{i}"] = (x, y)
            
    return positions


def calculate_graph_density(num_nodes: int, num_edges: int, directed: bool = True) -> float:
    """
    Calculate graph density.
    
    Args:
        num_nodes: Number of nodes
        num_edges: Number of edges
        directed: Whether the graph is directed
        
    Returns:
        Graph density (0.0 to 1.0)
    """
    if num_nodes <= 1:
        return 0.0
        
    max_edges = num_nodes * (num_nodes - 1)
    if not directed:
        max_edges = max_edges // 2
        
    return num_edges / max_edges


def find_shortest_path_length(graph_manager, source: str, target: str) -> Optional[int]:
    """
    Find the shortest path length between two nodes.
    
    Args:
        graph_manager: GraphManager instance
        source: Source node
        target: Target node
        
    Returns:
        Shortest path length or None if no path exists
    """
    try:
        import networkx as nx
        graph = graph_manager.graph
        
        if source not in graph or target not in graph:
            return None
            
        # Use NetworkX to find shortest path length
        if graph_manager.directed:
            length = nx.shortest_path_length(graph, source, target)
        else:
            length = nx.shortest_path_length(graph, source, target)
            
        return length
        
    except Exception as e:
        logger.warning(f"Error finding shortest path length: {e}")
        return None


def calculate_path_cost(graph_manager, path: List[str]) -> float:
    """
    Calculate total cost of a path.
    
    Args:
        graph_manager: GraphManager instance
        path: List of nodes forming the path
        
    Returns:
        Total path cost
    """
    if not path or len(path) < 2:
        return 0.0
        
    total_cost = 0.0
    for i in range(len(path) - 1):
        u, v = path[i], path[i + 1]
        weight = graph_manager.get_edge_weight(u, v)
        if weight is not None:
            total_cost += weight
        else:
            # If edge doesn't exist, return infinity
            return float('inf')
            
    return total_cost


def is_path_valid(graph_manager, path: List[str]) -> bool:
    """
    Check if a path is valid in the graph.
    
    Args:
        graph_manager: GraphManager instance
        path: List of nodes forming the path
        
    Returns:
        True if path is valid, False otherwise
    """
    if not path or len(path) < 2:
        return False
        
    # Check if all nodes exist
    for node in path:
        if node not in graph_manager.graph:
            return False
            
    # Check if all edges exist
    for i in range(len(path) - 1):
        u, v = path[i], path[i + 1]
        if not graph_manager.graph.has_edge(u, v):
            return False
            
    return True


def get_algorithm_info(algorithm_name: str) -> Dict[str, Any]:
    """
    Get information about an algorithm.
    
    Args:
        algorithm_name: Name of the algorithm
        
    Returns:
        Dictionary with algorithm information
    """
    algorithm_info = {
        'bfs': {
            'name': 'Breadth-First Search',
            'time_complexity': 'O(V + E)',
            'space_complexity': 'O(V)',
            'description': 'Explores nodes level by level, guaranteeing shortest path in unweighted graphs.',
            'suitable_for': ['Unweighted graphs', 'Shortest path by edges', 'Level-by-level exploration'],
            'limitations': ['Does not consider edge weights', 'May not find optimal path in weighted graphs']
        },
        'dfs': {
            'name': 'Depth-First Search',
            'time_complexity': 'O(V + E)',
            'space_complexity': 'O(V)',
            'description': 'Explores paths as deeply as possible before backtracking.',
            'suitable_for': ['Path exploration', 'Cycle detection', 'Maze solving'],
            'limitations': ['Does not guarantee shortest path', 'May explore very long paths']
        },
        'dijkstra': {
            'name': "Dijkstra's Algorithm",
            'time_complexity': 'O((V + E) log V)',
            'space_complexity': 'O(V)',
            'description': 'Finds shortest paths from a source to all other nodes in weighted graphs.',
            'suitable_for': ['Weighted graphs', 'Single-source shortest path', 'GPS navigation'],
            'limitations': ['Cannot handle negative weights', 'Requires non-negative weights']
        },
        'astar': {
            'name': 'A* Algorithm',
            'time_complexity': 'O(b^d)',
            'space_complexity': 'O(b^d)',
            'description': 'Combines Dijkstra with heuristic to guide search towards target.',
            'suitable_for': ['Heuristic-guided pathfinding', 'Game AI', 'Robotics navigation'],
            'limitations': ['Requires admissible heuristic', 'Cannot handle negative weights']
        },
        'bellman_ford': {
            'name': 'Bellman-Ford Algorithm',
            'time_complexity': 'O(V * E)',
            'space_complexity': 'O(V)',
            'description': 'Finds shortest paths and detects negative cycles.',
            'suitable_for': ['Graphs with negative weights', 'Negative cycle detection'],
            'limitations': ['Higher time complexity', 'Requires directed graph']
        },
        'floyd_warshall': {
            'name': 'Floyd-Warshall Algorithm',
            'time_complexity': 'O(V³)',
            'space_complexity': 'O(V²)',
            'description': 'Finds shortest paths between all pairs of nodes.',
            'suitable_for': ['All-pairs shortest path', 'Dense graphs'],
            'limitations': ['High time and space complexity', 'Less efficient for sparse graphs']
        }
    }
    
    return algorithm_info.get(algorithm_name.lower(), {})


def create_sample_graphs() -> Dict[str, Any]:
    """
    Create sample graphs for demonstration.
    
    Returns:
        Dictionary with sample graph configurations
    """
    return {
        'simple_path': {
            'nodes': ['A', 'B', 'C', 'D', 'E'],
            'edges': [('A', 'B', 1), ('B', 'C', 2), ('C', 'D', 1), ('D', 'E', 3)],
            'source': 'A',
            'target': 'E',
            'description': 'Simple linear path'
        },
        'grid_3x3': {
            'nodes': [f'({i},{j})' for i in range(3) for j in range(3)],
            'edges': [
                ('(0,0)', '(0,1)', 1), ('(0,1)', '(0,2)', 1),
                ('(0,0)', '(1,0)', 1), ('(1,0)', '(2,0)', 1),
                ('(1,0)', '(1,1)', 1), ('(1,1)', '(1,2)', 1),
                ('(0,1)', '(1,1)', 1), ('(1,1)', '(2,1)', 1),
                ('(0,2)', '(1,2)', 1), ('(1,2)', '(2,2)', 1),
                ('(2,0)', '(2,1)', 1), ('(2,1)', '(2,2)', 1)
            ],
            'source': '(0,0)',
            'target': '(2,2)',
            'description': '3x3 grid graph'
        },
        'complex_network': {
            'nodes': ['A', 'B', 'C', 'D', 'E', 'F', 'G'],
            'edges': [
                ('A', 'B', 4), ('A', 'C', 2), ('B', 'C', 1), ('B', 'D', 5),
                ('C', 'D', 8), ('C', 'E', 10), ('D', 'E', 2), ('D', 'F', 6),
                ('E', 'F', 3), ('F', 'G', 1)
            ],
            'source': 'A',
            'target': 'G',
            'description': 'Complex network with multiple paths'
        }
    }


def export_graph_to_networkx(graph_manager) -> Any:
    """
    Export GraphManager to NetworkX graph.
    
    Args:
        graph_manager: GraphManager instance
        
    Returns:
        NetworkX graph object
    """
    import networkx as nx
    
    if graph_manager.directed:
        nx_graph = nx.DiGraph()
    else:
        nx_graph = nx.Graph()
        
    # Add nodes
    for node in graph_manager.get_nodes():
        nx_graph.add_node(node)
        
    # Add edges
    for u, v, data in graph_manager.get_edges():
        nx_graph.add_edge(u, v, **data)
        
    return nx_graph


def import_graph_from_networkx(nx_graph, graph_manager) -> None:
    """
    Import NetworkX graph to GraphManager.
    
    Args:
        nx_graph: NetworkX graph object
        graph_manager: GraphManager instance to populate
    """
    # Clear existing graph
    graph_manager.clear()
    
    # Set directed property
    graph_manager.directed = nx_graph.is_directed()
    
    # Add nodes
    for node in nx_graph.nodes():
        graph_manager.add_node(node)
        
    # Add edges
    for u, v, data in nx_graph.edges(data=True):
        weight = data.get('weight', 1.0)
        graph_manager.add_edge(u, v, weight=weight)
