"""
Graph Validator - Validation and integrity checking for graphs.

This module provides validation functions to ensure graph integrity
and compatibility with different pathfinding algorithms.
"""

import networkx as nx
from typing import List, Tuple, Dict, Optional, Set
import logging

logger = logging.getLogger(__name__)


class GraphValidator:
    """
    Validates graph properties and ensures compatibility with algorithms.
    """
    
    @staticmethod
    def validate_graph_for_algorithm(graph_manager, algorithm: str) -> Tuple[bool, List[str]]:
        """
        Validate graph for specific algorithm requirements.
        
        Args:
            graph_manager: GraphManager instance
            algorithm: Algorithm name ('bfs', 'dfs', 'dijkstra', 'astar', 'bellman_ford', 'floyd_warshall')
            
        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        errors = []
        graph = graph_manager.graph
        
        # Basic graph validation
        if graph.number_of_nodes() == 0:
            errors.append("Graph has no nodes")
            return False, errors
            
        if graph.number_of_edges() == 0:
            errors.append("Graph has no edges")
            return False, errors
            
        # Check source and target nodes
        source, target = graph_manager.get_source_target()
        if not source or not target:
            errors.append("Source and target nodes must be set")
            
        if source and source not in graph:
            errors.append(f"Source node '{source}' not in graph")
            
        if target and target not in graph:
            errors.append(f"Target node '{target}' not in graph")
            
        # Algorithm-specific validation
        if algorithm in ['dijkstra', 'astar']:
            if graph_manager.has_negative_weights():
                errors.append(f"{algorithm.title()} cannot handle negative weights")
                
        if algorithm == 'bellman_ford':
            if not graph_manager.directed:
                errors.append("Bellman-Ford requires a directed graph")
                
        if algorithm == 'floyd_warshall':
            # Floyd-Warshall works on any graph but is most efficient on dense graphs
            pass
            
        # Connectivity check
        if not graph_manager.is_connected():
            errors.append("Graph is not connected - some nodes may be unreachable")
            
        # Check for isolated nodes
        isolated_nodes = list(nx.isolates(graph))
        if isolated_nodes:
            errors.append(f"Isolated nodes found: {isolated_nodes}")
            
        return len(errors) == 0, errors
        
    @staticmethod
    def validate_edge_weights(graph_manager) -> Tuple[bool, List[str]]:
        """
        Validate edge weights in the graph.
        
        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        errors = []
        graph = graph_manager.graph
        
        for u, v, data in graph.edges(data=True):
            weight = data.get('weight', 1.0)
            
            if not isinstance(weight, (int, float)):
                errors.append(f"Edge {u}->{v} has non-numeric weight: {weight}")
            elif weight < 0:
                errors.append(f"Edge {u}->{v} has negative weight: {weight}")
            elif weight == 0:
                errors.append(f"Edge {u}->{v} has zero weight")
            elif weight > 1000:  # Arbitrary upper limit
                errors.append(f"Edge {u}->{v} has very large weight: {weight}")
                
        return len(errors) == 0, errors
        
    @staticmethod
    def validate_node_names(graph_manager) -> Tuple[bool, List[str]]:
        """
        Validate node naming conventions.
        
        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        errors = []
        graph = graph_manager.graph
        
        for node in graph.nodes():
            if not isinstance(node, str):
                errors.append(f"Node must be string: {node}")
            elif len(node.strip()) == 0:
                errors.append("Node name cannot be empty")
            elif len(node) > 50:  # Arbitrary limit
                errors.append(f"Node name too long: {node}")
            elif not node.replace('_', '').replace('-', '').isalnum():
                errors.append(f"Node name contains invalid characters: {node}")
                
        return len(errors) == 0, errors
        
    @staticmethod
    def check_path_exists(graph_manager) -> Tuple[bool, Optional[List[str]]]:
        """
        Check if a path exists between source and target.
        
        Returns:
            Tuple of (path_exists, path_if_exists)
        """
        source, target = graph_manager.get_source_target()
        if not source or not target:
            return False, None
            
        graph = graph_manager.graph
        if source not in graph or target not in graph:
            return False, None
            
        try:
            if graph_manager.directed:
                path = nx.shortest_path(graph, source, target)
            else:
                path = nx.shortest_path(graph, source, target)
            return True, path
        except nx.NetworkXNoPath:
            return False, None
            
    @staticmethod
    def detect_negative_cycles(graph_manager) -> Tuple[bool, List[List[str]]]:
        """
        Detect negative cycles in the graph.
        
        Returns:
            Tuple of (has_negative_cycles, list_of_cycles)
        """
        if not graph_manager.directed:
            return False, []
            
        graph = graph_manager.graph
        try:
            # Use NetworkX to detect negative cycles
            cycles = list(nx.simple_cycles(graph))
            negative_cycles = []
            
            for cycle in cycles:
                if len(cycle) > 1:  # Skip self-loops
                    cycle_weight = 0
                    for i in range(len(cycle)):
                        u, v = cycle[i], cycle[(i + 1) % len(cycle)]
                        if graph.has_edge(u, v):
                            cycle_weight += graph[u][v].get('weight', 1.0)
                    
                    if cycle_weight < 0:
                        negative_cycles.append(cycle)
                        
            return len(negative_cycles) > 0, negative_cycles
            
        except Exception as e:
            logger.warning(f"Error detecting negative cycles: {e}")
            return False, []
            
    @staticmethod
    def get_graph_statistics(graph_manager) -> Dict[str, any]:
        """
        Get comprehensive graph statistics.
        
        Returns:
            Dictionary of graph statistics
        """
        graph = graph_manager.graph
        
        stats = {
            'num_nodes': graph.number_of_nodes(),
            'num_edges': graph.number_of_edges(),
            'density': nx.density(graph),
            'is_connected': graph_manager.is_connected(),
            'has_negative_weights': graph_manager.has_negative_weights(),
            'is_directed': graph_manager.directed,
            'average_degree': sum(dict(graph.degree()).values()) / graph.number_of_nodes() if graph.number_of_nodes() > 0 else 0,
            'max_degree': max(dict(graph.degree()).values()) if graph.number_of_nodes() > 0 else 0,
            'min_degree': min(dict(graph.degree()).values()) if graph.number_of_nodes() > 0 else 0,
        }
        
        # Add weight statistics
        weights = [data.get('weight', 1.0) for _, _, data in graph.edges(data=True)]
        if weights:
            stats.update({
                'min_weight': min(weights),
                'max_weight': max(weights),
                'avg_weight': sum(weights) / len(weights),
                'total_weight': sum(weights)
            })
            
        # Add path statistics
        source, target = graph_manager.get_source_target()
        if source and target and source in graph and target in graph:
            try:
                shortest_path_length = nx.shortest_path_length(graph, source, target, weight='weight')
                stats['shortest_path_length'] = shortest_path_length
            except nx.NetworkXNoPath:
                stats['shortest_path_length'] = None
                
        return stats
        
    @staticmethod
    def suggest_improvements(graph_manager) -> List[str]:
        """
        Suggest improvements for the graph.
        
        Returns:
            List of improvement suggestions
        """
        suggestions = []
        graph = graph_manager.graph
        
        # Check density
        density = nx.density(graph)
        if density < 0.1:
            suggestions.append("Graph is very sparse - consider adding more edges for better connectivity")
        elif density > 0.8:
            suggestions.append("Graph is very dense - consider removing unnecessary edges for better performance")
            
        # Check for isolated nodes
        isolated = list(nx.isolates(graph))
        if isolated:
            suggestions.append(f"Remove isolated nodes: {isolated}")
            
        # Check for very high degree nodes
        degrees = dict(graph.degree())
        max_degree = max(degrees.values()) if degrees else 0
        if max_degree > graph.number_of_nodes() * 0.5:
            suggestions.append("Some nodes have very high degree - consider graph restructuring")
            
        # Check weight distribution
        weights = [data.get('weight', 1.0) for _, _, data in graph.edges(data=True)]
        if weights:
            weight_ratio = max(weights) / min(weights) if min(weights) > 0 else float('inf')
            if weight_ratio > 100:
                suggestions.append("Large variation in edge weights - consider normalizing weights")
                
        return suggestions
