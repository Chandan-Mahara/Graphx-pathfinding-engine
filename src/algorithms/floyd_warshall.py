"""
Floyd-Warshall Algorithm Implementation.

This module implements the Floyd-Warshall algorithm for all-pairs shortest path
finding with step-by-step execution and visualization support.
"""

from typing import List, Dict, Optional, Tuple
from .base_algorithm import BaseAlgorithm, AlgorithmResult, AlgorithmStep, StepType
import logging

logger = logging.getLogger(__name__)


class FloydWarshallAlgorithm(BaseAlgorithm):
    """
    Floyd-Warshall algorithm for all-pairs shortest path finding.
    
    Floyd-Warshall finds shortest paths between all pairs of nodes
    in a weighted graph, including negative weights (but no negative cycles).
    """
    
    @property
    def name(self) -> str:
        return "Floyd-Warshall Algorithm"
        
    @property
    def time_complexity(self) -> str:
        return "O(V³)"
        
    @property
    def space_complexity(self) -> str:
        return "O(V²)"
        
    def _execute_algorithm(self) -> AlgorithmResult:
        """Execute Floyd-Warshall algorithm."""
        source, target = self.graph_manager.get_source_target()
        if not source or not target:
            return self._create_error_result("Source and target nodes must be set")
            
        nodes = self.graph_manager.get_nodes()
        num_nodes = len(nodes)
        
        if num_nodes == 0:
            return self._create_error_result("Graph has no nodes")
            
        # Initialize distance and path matrices
        distances = {}
        next_node = {}
        
        # Initialize with infinity and self-loops
        for i in nodes:
            distances[i] = {}
            next_node[i] = {}
            for j in nodes:
                if i == j:
                    distances[i][j] = 0
                    next_node[i][j] = j
                else:
                    distances[i][j] = float('inf')
                    next_node[i][j] = None
        
        # Initialize with direct edges
        for u, v, data in self.graph_manager.get_edges():
            weight = data.get('weight', 1.0)
            distances[u][v] = weight
            next_node[u][v] = v
            
        # Add initial step
        self._add_step(self._create_step(
            StepType.NODE_SELECTED,
            current_node=source,
            visited_nodes=[],
            distances={},
            previous_nodes={},
            queue_state=[],
            message=f"Starting Floyd-Warshall algorithm for all-pairs shortest paths"
        ))
        
        # Floyd-Warshall main algorithm
        for k in nodes:
            self._add_step(self._create_step(
                StepType.QUEUE_UPDATED,
                visited_nodes=[],
                distances={},
                previous_nodes={},
                queue_state=[],
                message=f"Floyd-Warshall iteration: considering intermediate node '{k}'"
            ))
            
            for i in nodes:
                for j in nodes:
                    # Check if path through k is shorter
                    if distances[i][k] + distances[k][j] < distances[i][j]:
                        old_distance = distances[i][j]
                        distances[i][j] = distances[i][k] + distances[k][j]
                        next_node[i][j] = next_node[i][k]
                        
                        # Add step for path update
                        self._add_step(self._create_step(
                            StepType.DISTANCE_UPDATED,
                            current_node=k,
                            visited_nodes=[],
                            distances={},
                            previous_nodes={},
                            queue_state=[],
                            message=f"Updated path {i} -> {j}: {old_distance} -> {distances[i][j]} (via {k})"
                        ))
        
        # Check for negative cycles
        negative_cycle_detected = False
        for i in nodes:
            if distances[i][i] < 0:
                negative_cycle_detected = True
                self._add_step(self._create_step(
                    StepType.NEGATIVE_CYCLE_DETECTED,
                    current_node=i,
                    visited_nodes=[],
                    distances={},
                    previous_nodes={},
                    queue_state=[],
                    message=f"Negative cycle detected involving node '{i}'"
                ))
                break
        
        if negative_cycle_detected:
            return AlgorithmResult(
                algorithm_name=self.name,
                path=None,
                total_cost=None,
                execution_time=0.0,
                steps=self.steps,
                nodes_visited=num_nodes,
                edges_explored=num_nodes * num_nodes,
                memory_usage=num_nodes * num_nodes,
                success=False,
                error_message="Negative cycle detected in graph",
                negative_cycle_detected=True
            )
        
        # Check if path exists from source to target
        if distances[source][target] == float('inf'):
            self._add_step(self._create_step(
                StepType.ALGORITHM_COMPLETE,
                visited_nodes=[],
                distances={},
                previous_nodes={},
                queue_state=[],
                message="No path found from source to target"
            ))
            
            return AlgorithmResult(
                algorithm_name=self.name,
                path=None,
                total_cost=None,
                execution_time=0.0,
                steps=self.steps,
                nodes_visited=num_nodes,
                edges_explored=num_nodes * num_nodes,
                memory_usage=num_nodes * num_nodes,
                success=False,
                error_message="No path found from source to target"
            )
        
        # Reconstruct path from source to target
        path = self._reconstruct_floyd_warshall_path(next_node, source, target)
        total_cost = distances[source][target]
        
        self._add_step(self._create_step(
            StepType.PATH_FOUND,
            current_node=target,
            visited_nodes=[],
            distances={},
            previous_nodes={},
            queue_state=[],
            path_found=path,
            message=f"Shortest path found from '{source}' to '{target}' with cost {total_cost}"
        ))
        
        return AlgorithmResult(
            algorithm_name=self.name,
            path=path,
            total_cost=total_cost,
            execution_time=0.0,  # Will be set by execute()
            steps=self.steps,
            nodes_visited=num_nodes,
            edges_explored=num_nodes * num_nodes,
            memory_usage=num_nodes * num_nodes,
            success=True
        )
        
    def _reconstruct_floyd_warshall_path(self, next_node: Dict[str, Dict[str, Optional[str]]], 
                                       source: str, target: str) -> Optional[List[str]]:
        """
        Reconstruct path using Floyd-Warshall next node matrix.
        
        Args:
            next_node: Next node matrix from Floyd-Warshall
            source: Source node
            target: Target node
            
        Returns:
            List of nodes forming the path, or None if no path exists
        """
        if next_node[source][target] is None:
            return None
            
        path = [source]
        current = source
        
        while current != target:
            current = next_node[current][target]
            path.append(current)
            
        return path
        
    def _get_description(self) -> str:
        return ("Floyd-Warshall algorithm finds shortest paths between all "
                "pairs of nodes in a weighted graph, including negative weights "
                "(but no negative cycles).")
        
    def _get_suitable_for(self) -> List[str]:
        return [
            "All-pairs shortest path",
            "Graphs with negative weights",
            "Dense graphs",
            "Network analysis",
            "Distance matrix computation"
        ]
        
    def _get_limitations(self) -> List[str]:
        return [
            "High time complexity O(V³)",
            "High space complexity O(V²)",
            "Cannot handle negative cycles",
            "Less efficient for sparse graphs"
        ]
        
    def _create_error_result(self, error_message: str) -> AlgorithmResult:
        """Create error result."""
        return AlgorithmResult(
            algorithm_name=self.name,
            path=None,
            total_cost=None,
            execution_time=0.0,
            steps=self.steps,
            nodes_visited=0,
            edges_explored=0,
            memory_usage=0,
            success=False,
            error_message=error_message
        )
