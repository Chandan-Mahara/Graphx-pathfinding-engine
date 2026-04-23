"""
BFS (Breadth-First Search) Algorithm Implementation.

This module implements the BFS algorithm for unweighted shortest path finding
with step-by-step execution and visualization support.
"""

import queue
from typing import List, Dict, Optional, Set
from .base_algorithm import BaseAlgorithm, AlgorithmResult, AlgorithmStep, StepType
import logging

logger = logging.getLogger(__name__)


class BFSAlgorithm(BaseAlgorithm):
    """
    Breadth-First Search algorithm for unweighted shortest path finding.
    
    BFS explores nodes level by level, guaranteeing the shortest path
    in terms of NUMBER OF EDGES (not edge weights).
    
    ⚠️ IMPORTANT: BFS does NOT find optimal paths in weighted graphs!
    For weighted graphs, use Dijkstra or A* instead.
    """
    
    @property
    def name(self) -> str:
        return "Breadth-First Search (BFS)"
        
    @property
    def time_complexity(self) -> str:
        return "O(V + E)"
        
    @property
    def space_complexity(self) -> str:
        return "O(V)"
        
    def _execute_algorithm(self) -> AlgorithmResult:
        """Execute BFS algorithm."""
        source, target = self.graph_manager.get_source_target()
        if not source or not target:
            return self._create_error_result("Source and target nodes must be set")
            
        # Initialize data structures
        visited = set()
        queue_nodes = queue.Queue()
        previous_nodes = {source: None}
        distances = {source: 0}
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
            message=f"Starting BFS from source node '{source}'"
        ))
        
        # Start BFS
        queue_nodes.put(source)
        visited.add(source)
        
        while not queue_nodes.empty():
            current = queue_nodes.get()
            nodes_visited += 1
            
            # Add step for node selection
            self._add_step(self._create_step(
                StepType.NODE_SELECTED,
                current_node=current,
                visited_nodes=list(visited),
                distances=distances.copy(),
                previous_nodes=previous_nodes.copy(),
                queue_state=list(queue_nodes.queue),
                message=f"Processing node '{current}' (distance: {distances[current]})"
            ))
            
            # Check if target found
            if current == target:
                path = self._reconstruct_path(previous_nodes, source, target)
                total_cost = self._calculate_path_cost(path) if path else 0.0
                
                self._add_step(self._create_step(
                    StepType.PATH_FOUND,
                    current_node=current,
                    visited_nodes=list(visited),
                    distances=distances.copy(),
                    previous_nodes=previous_nodes.copy(),
                    queue_state=list(queue_nodes.queue),
                    path_found=path,
                    message=f"Target node '{target}' found! Path: {' -> '.join(path)}"
                ))
                
                return AlgorithmResult(
                    algorithm_name=self.name,
                    path=path,
                    total_cost=total_cost,
                    execution_time=0.0,  # Will be set by execute()
                    steps=self.steps,
                    nodes_visited=nodes_visited,
                    edges_explored=edges_explored,
                    memory_usage=len(visited) + queue_nodes.qsize(),
                    success=True
                )
            
            # Explore neighbors
            for neighbor in self.graph_manager.get_neighbors(current):
                edges_explored += 1
                
                if neighbor not in visited:
                    visited.add(neighbor)
                    previous_nodes[neighbor] = current
                    # BFS finds shortest path in terms of NUMBER OF EDGES (unweighted)
                    # But we still need to track actual edge weights for cost calculation
                    edge_weight = self.graph_manager.get_edge_weight(current, neighbor)
                    if edge_weight is None:
                        edge_weight = 1.0
                    distances[neighbor] = distances[current] + edge_weight
                    queue_nodes.put(neighbor)
                    
                    # Add step for edge exploration
                    self._add_step(self._create_step(
                        StepType.EDGE_RELAXED,
                        current_node=current,
                        visited_nodes=list(visited),
                        distances=distances.copy(),
                        previous_nodes=previous_nodes.copy(),
                        queue_state=list(queue_nodes.queue),
                        edge_processed=(current, neighbor),
                        message=f"Discovered node '{neighbor}' via edge {current} -> {neighbor}"
                    ))
        
        # No path found
        self._add_step(self._create_step(
            StepType.ALGORITHM_COMPLETE,
            visited_nodes=list(visited),
            distances=distances.copy(),
            previous_nodes=previous_nodes.copy(),
            queue_state=[],
            message="BFS completed - no path found to target"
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
        return ("Breadth-First Search explores nodes level by level, "
                "guaranteeing the shortest path in terms of number of edges.")
        
    def _get_suitable_for(self) -> List[str]:
        return [
            "Unweighted graphs",
            "Shortest path by number of edges",
            "Level-by-level exploration",
            "Social network analysis"
        ]
        
    def _get_limitations(self) -> List[str]:
        return [
            "⚠️ Does NOT find optimal paths in weighted graphs",
            "Only finds shortest path by edge count, not weight",
            "May not find optimal path in weighted graphs",
            "Memory usage can be high for wide graphs",
            "Use Dijkstra or A* for weighted graph optimization"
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
