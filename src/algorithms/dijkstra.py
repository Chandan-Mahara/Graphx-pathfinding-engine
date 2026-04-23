"""
Dijkstra's Algorithm Implementation.

This module implements Dijkstra's algorithm for single-source shortest path
finding with step-by-step execution and visualization support.
"""

import heapq
from typing import List, Dict, Optional, Tuple
from .base_algorithm import BaseAlgorithm, AlgorithmResult, AlgorithmStep, StepType
import logging

logger = logging.getLogger(__name__)


class DijkstraAlgorithm(BaseAlgorithm):
    """
    Dijkstra's algorithm for single-source shortest path finding.
    
    Dijkstra's algorithm finds the shortest path from a source node to
    all other nodes in a weighted graph with non-negative edge weights.
    """
    
    @property
    def name(self) -> str:
        return "Dijkstra's Algorithm"
        
    @property
    def time_complexity(self) -> str:
        return "O((V + E) log V)"
        
    @property
    def space_complexity(self) -> str:
        return "O(V)"
        
    def _execute_algorithm(self) -> AlgorithmResult:
        """Execute Dijkstra's algorithm."""
        source, target = self.graph_manager.get_source_target()
        if not source or not target:
            return self._create_error_result("Source and target nodes must be set")
            
        # Check for negative weights
        if self.graph_manager.has_negative_weights():
            return self._create_error_result("Dijkstra's algorithm cannot handle negative weights")
            
        # Initialize data structures
        distances = {node: float('inf') for node in self.graph_manager.get_nodes()}
        distances[source] = 0
        previous_nodes = {node: None for node in self.graph_manager.get_nodes()}
        visited = set()
        
        # Priority queue: (distance, node)
        priority_queue = [(0, source)]
        heapq.heapify(priority_queue)
        
        nodes_visited = 0
        edges_explored = 0
        
        # Add initial step
        self._add_step(self._create_step(
            StepType.NODE_SELECTED,
            current_node=source,
            visited_nodes=[source],
            distances=distances.copy(),
            previous_nodes=previous_nodes.copy(),
            queue_state=[(source, 0)],
            message=f"Starting Dijkstra's algorithm from source node '{source}'"
        ))
        
        while priority_queue:
            current_distance, current = heapq.heappop(priority_queue)
            
            # Skip if already visited
            if current in visited:
                continue
                
            visited.add(current)
            nodes_visited += 1  # Count only when actually processing
            
            # Add step for node selection
            self._add_step(self._create_step(
                StepType.NODE_SELECTED,
                current_node=current,
                visited_nodes=list(visited),
                distances=distances.copy(),
                previous_nodes=previous_nodes.copy(),
                queue_state=[(node, dist) for dist, node in priority_queue],
                message=f"Processing node '{current}' (distance: {current_distance})"
            ))
            
            # Check if target found
            if current == target:
                path = self._reconstruct_path(previous_nodes, source, target)
                total_cost = distances[target]
                
                self._add_step(self._create_step(
                    StepType.PATH_FOUND,
                    current_node=current,
                    visited_nodes=list(visited),
                    distances=distances.copy(),
                    previous_nodes=previous_nodes.copy(),
                    queue_state=[(node, dist) for dist, node in priority_queue],
                    path_found=path,
                    message=f"Target node '{target}' found! Shortest distance: {total_cost}"
                ))
                
                return AlgorithmResult(
                    algorithm_name=self.name,
                    path=path,
                    total_cost=total_cost,
                    execution_time=0.0,  # Will be set by execute()
                    steps=self.steps,
                    nodes_visited=nodes_visited,
                    edges_explored=edges_explored,
                    memory_usage=len(visited) + len(priority_queue),
                    success=True
                )
            
            # Explore neighbors
            for neighbor in self.graph_manager.get_neighbors(current):
                edges_explored += 1
                
                if neighbor not in visited:
                    edge_weight = self.graph_manager.get_edge_weight(current, neighbor)
                    if edge_weight is None:
                        continue
                        
                    new_distance = current_distance + edge_weight
                    
                    # Relax edge if shorter path found
                    if new_distance < distances[neighbor]:
                        old_distance = distances[neighbor]
                        distances[neighbor] = new_distance
                        previous_nodes[neighbor] = current
                        heapq.heappush(priority_queue, (new_distance, neighbor))
                        
                        # Add step for edge relaxation
                        self._add_step(self._create_step(
                            StepType.EDGE_RELAXED,
                            current_node=current,
                            visited_nodes=list(visited),
                            distances=distances.copy(),
                            previous_nodes=previous_nodes.copy(),
                            queue_state=[(node, dist) for dist, node in priority_queue],
                            edge_processed=(current, neighbor),
                            message=f"Relaxed edge {current} -> {neighbor}: {old_distance} -> {new_distance}"
                        ))
                    else:
                        # Add step for edge exploration without relaxation
                        self._add_step(self._create_step(
                            StepType.EDGE_RELAXED,
                            current_node=current,
                            visited_nodes=list(visited),
                            distances=distances.copy(),
                            previous_nodes=previous_nodes.copy(),
                            queue_state=[(node, dist) for dist, node in priority_queue],
                            edge_processed=(current, neighbor),
                            message=f"Explored edge {current} -> {neighbor}: no relaxation needed"
                        ))
        
        # No path found
        self._add_step(self._create_step(
            StepType.ALGORITHM_COMPLETE,
            visited_nodes=list(visited),
            distances=distances.copy(),
            previous_nodes=previous_nodes.copy(),
            queue_state=[],
            message="Dijkstra's algorithm completed - no path found to target"
        ))
        
        return AlgorithmResult(
            algorithm_name=self.name,
            path=None,
            total_cost=None,
            execution_time=0.0,
            steps=self.steps,
            nodes_visited=nodes_visited,
            edges_explored=edges_explored,
            memory_usage=len(visited),
            success=False,
            error_message="No path found from source to target"
        )
        
    def _get_description(self) -> str:
        return ("Dijkstra's algorithm finds the shortest path from a source "
                "node to all other nodes in a weighted graph with non-negative "
                "edge weights using a greedy approach.")
        
    def _get_suitable_for(self) -> List[str]:
        return [
            "Weighted graphs with non-negative weights",
            "Single-source shortest path",
            "Network routing",
            "GPS navigation",
            "Resource allocation"
        ]
        
    def _get_limitations(self) -> List[str]:
        return [
            "Cannot handle negative edge weights",
            "Requires non-negative weights",
            "May not be optimal for very sparse graphs",
            "Memory usage can be high for large graphs"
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
