"""
DFS (Depth-First Search) Algorithm Implementation.

This module implements the DFS algorithm for path exploration
with step-by-step execution and visualization support.
"""

from typing import List, Dict, Optional, Set
from .base_algorithm import BaseAlgorithm, AlgorithmResult, AlgorithmStep, StepType
import logging

logger = logging.getLogger(__name__)


class DFSAlgorithm(BaseAlgorithm):
    """
    Depth-First Search algorithm for path exploration.
    
    DFS explores paths as deeply as possible before backtracking.
    While it doesn't guarantee the shortest path, it's useful for
    path exploration and can find any path if one exists.
    """
    
    @property
    def name(self) -> str:
        return "Depth-First Search (DFS)"
        
    @property
    def time_complexity(self) -> str:
        return "O(V + E)"
        
    @property
    def space_complexity(self) -> str:
        return "O(V)"
        
    def _execute_algorithm(self) -> AlgorithmResult:
        """Execute DFS algorithm."""
        source, target = self.graph_manager.get_source_target()
        if not source or not target:
            return self._create_error_result("Source and target nodes must be set")
            
        # Initialize data structures
        visited = set()
        stack = [source]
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
            message=f"Starting DFS from source node '{source}'"
        ))
        
        while stack:
            current = stack.pop()
            
            # Skip if already visited (for visualization purposes)
            if current in visited:
                continue
                
            visited.add(current)
            nodes_visited += 1
            
            # Add step for node selection
            self._add_step(self._create_step(
                StepType.NODE_SELECTED,
                current_node=current,
                visited_nodes=list(visited),
                distances=distances.copy(),
                previous_nodes=previous_nodes.copy(),
                queue_state=[(node, distances.get(node, 0)) for node in stack],
                message=f"Processing node '{current}' (depth: {distances[current]})"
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
                    queue_state=[(node, distances.get(node, 0)) for node in stack],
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
                    memory_usage=len(visited) + len(stack),
                    success=True
                )
            
            # Add neighbors to stack (in reverse order for consistent exploration)
            neighbors = self.graph_manager.get_neighbors(current)
            neighbors.reverse()  # Reverse to maintain consistent order
            
            for neighbor in neighbors:
                edges_explored += 1
                
                if neighbor not in visited and neighbor not in stack:
                    # For DFS, we don't care about shortest path, just find ANY path
                    # Use actual edge weights for proper cost calculation
                    edge_weight = self.graph_manager.get_edge_weight(current, neighbor)
                    if edge_weight is None:
                        edge_weight = 1.0
                    
                    previous_nodes[neighbor] = current
                    distances[neighbor] = distances[current] + edge_weight
                    stack.append(neighbor)
                    
                    # Add step for edge exploration
                    self._add_step(self._create_step(
                        StepType.EDGE_RELAXED,
                        current_node=current,
                        visited_nodes=list(visited),
                        distances=distances.copy(),
                        previous_nodes=previous_nodes.copy(),
                        queue_state=[(node, distances.get(node, 0)) for node in stack],
                        edge_processed=(current, neighbor),
                        message=f"Added node '{neighbor}' to stack via edge {current} -> {neighbor}"
                    ))
        
        # No path found
        self._add_step(self._create_step(
            StepType.ALGORITHM_COMPLETE,
            visited_nodes=list(visited),
            distances=distances.copy(),
            previous_nodes=previous_nodes.copy(),
            queue_state=[],
            message="DFS completed - no path found to target"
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
        return ("Depth-First Search explores paths as deeply as possible "
                "before backtracking. Useful for path exploration and "
                "can find any path if one exists.")
        
    def _get_suitable_for(self) -> List[str]:
        return [
            "Path exploration",
            "Cycle detection",
            "Topological sorting",
            "Maze solving",
            "Game tree exploration"
        ]
        
    def _get_limitations(self) -> List[str]:
        return [
            "Does not guarantee shortest path",
            "May explore very long paths before finding target",
            "Can get stuck in deep branches",
            "Not optimal for weighted graphs"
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
