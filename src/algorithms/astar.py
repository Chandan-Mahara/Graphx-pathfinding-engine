

import heapq
from typing import List, Dict, Optional, Tuple, Callable
from .base_algorithm import BaseAlgorithm, AlgorithmResult, AlgorithmStep, StepType
import math
import logging

logger = logging.getLogger(__name__)


class AStarAlgorithm(BaseAlgorithm):
  
    
    def __init__(self, graph_manager, heuristic_func: Optional[Callable[[str, str], float]] = None):
     
        super().__init__(graph_manager)
        self.heuristic_func = heuristic_func or self._default_heuristic
        
    @property
    def name(self) -> str:
        return "A* Algorithm"
        
    @property
    def time_complexity(self) -> str:
        return "O(b^d) where b is branching factor, d is depth"
        
    @property
    def space_complexity(self) -> str:
        return "O(b^d)"
        
    def _default_heuristic(self, node1: str, node2: str) -> float:
        """
        Default heuristic function using Euclidean distance.
        
        Args:
            node1: First node
            node2: Second node
            
        Returns:
            Euclidean distance between nodes
        """
        pos1 = self.graph_manager.get_node_position(node1)
        pos2 = self.graph_manager.get_node_position(node2)
        
        if pos1 and pos2:
            # Use Euclidean distance with conservative scaling for admissibility
            # Scale by 0.01 to ensure it never overestimates while providing guidance
            dx = pos1[0] - pos2[0]
            dy = pos1[1] - pos2[1]
            euclidean_distance = math.sqrt(dx * dx + dy * dy)
            return euclidean_distance * 0.01  # Very conservative to ensure admissibility
        else:
            # Fallback: use Manhattan distance based on node names if possible
            # This is a simple heuristic for when positions aren't available
            try:
                # Try to extract coordinates from node names like "(0,0)" or "node_0"
                if '(' in node1 and ')' in node1 and '(' in node2 and ')' in node2:
                    # Extract coordinates from format like "(0,0)"
                    coords1 = eval(node1)
                    coords2 = eval(node2)
                    return abs(coords1[0] - coords2[0]) + abs(coords1[1] - coords2[1])
                elif 'node_' in node1 and 'node_' in node2:
                    # Extract numbers from format like "node_0"
                    num1 = int(node1.split('_')[1])
                    num2 = int(node2.split('_')[1])
                    return abs(num1 - num2)
                else:
                    # Default fallback
                    return 1.0
            except:
                return 1.0
            
    def _execute_algorithm(self) -> AlgorithmResult:
        """Execute A* algorithm."""
        source, target = self.graph_manager.get_source_target()
        if not source or not target:
            return self._create_error_result("Source and target nodes must be set")
            
        # Check for negative weights
        if self.graph_manager.has_negative_weights():
            return self._create_error_result("A* algorithm cannot handle negative weights")
            
        # Initialize data structures
        g_scores = {node: float('inf') for node in self.graph_manager.get_nodes()}
        g_scores[source] = 0
        
        f_scores = {node: float('inf') for node in self.graph_manager.get_nodes()}
        f_scores[source] = self.heuristic_func(source, target)
        
        previous_nodes = {node: None for node in self.graph_manager.get_nodes()}
        visited = set()
        
        # Priority queue: (f_score, node)
        priority_queue = [(f_scores[source], source)]
        heapq.heapify(priority_queue)
        
        nodes_visited = 0
        edges_explored = 0
        
        # Add initial step
        self._add_step(self._create_step(
            StepType.NODE_SELECTED,
            current_node=source,
            visited_nodes=[source],
            distances=g_scores.copy(),
            previous_nodes=previous_nodes.copy(),
            queue_state=[(source, f_scores[source])],
            message=f"Starting A* algorithm from source node '{source}' (f_score: {f_scores[source]:.2f})"
        ))
        
        while priority_queue:
            current_f_score, current = heapq.heappop(priority_queue)
            
            # Skip if already visited
            if current in visited:
                continue
                
            visited.add(current)
            nodes_visited += 1
            
            # Add step for node selection
            self._add_step(self._create_step(
                StepType.NODE_SELECTED,
                current_node=current,
                visited_nodes=list(visited),
                distances=g_scores.copy(),
                previous_nodes=previous_nodes.copy(),
                queue_state=[(f_score, node) for f_score, node in priority_queue],
                message=f"Processing node '{current}' (g_score: {g_scores[current]:.2f}, f_score: {current_f_score:.2f})"
            ))
            
            # Check if target found
            if current == target:
                path = self._reconstruct_path(previous_nodes, source, target)
                total_cost = g_scores[target]
                
                self._add_step(self._create_step(
                    StepType.PATH_FOUND,
                    current_node=current,
                    visited_nodes=list(visited),
                    distances=g_scores.copy(),
                    previous_nodes=previous_nodes.copy(),
                    queue_state=[(f_score, node) for f_score, node in priority_queue],
                    path_found=path,
                    message=f"Target node '{target}' found! Shortest distance: {total_cost:.2f}"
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
                
                edge_weight = self.graph_manager.get_edge_weight(current, neighbor)
                if edge_weight is None:
                    continue
                    
                tentative_g_score = g_scores[current] + edge_weight
                
                # Only process if this is a better path to neighbor
                if tentative_g_score < g_scores[neighbor]:
                    old_g_score = g_scores[neighbor]
                    g_scores[neighbor] = tentative_g_score
                    f_scores[neighbor] = tentative_g_score + self.heuristic_func(neighbor, target)
                    previous_nodes[neighbor] = current
                    heapq.heappush(priority_queue, (f_scores[neighbor], neighbor))
                    
                    # Add step for edge relaxation
                    self._add_step(self._create_step(
                        StepType.EDGE_RELAXED,
                        current_node=current,
                        visited_nodes=list(visited),
                        distances=g_scores.copy(),
                        previous_nodes=previous_nodes.copy(),
                        queue_state=[(f_score, node) for f_score, node in priority_queue],
                        edge_processed=(current, neighbor),
                        message=f"Relaxed edge {current} -> {neighbor}: g_score {old_g_score:.2f} -> {tentative_g_score:.2f}"
                    ))
                else:
                    # Add step for edge exploration without relaxation
                    self._add_step(self._create_step(
                        StepType.EDGE_RELAXED,
                        current_node=current,
                        visited_nodes=list(visited),
                        distances=g_scores.copy(),
                        previous_nodes=previous_nodes.copy(),
                        queue_state=[(f_score, node) for f_score, node in priority_queue],
                        edge_processed=(current, neighbor),
                        message=f"Explored edge {current} -> {neighbor}: no relaxation needed"
                    ))
        
        # No path found
        self._add_step(self._create_step(
            StepType.ALGORITHM_COMPLETE,
            visited_nodes=list(visited),
            distances=g_scores.copy(),
            previous_nodes=previous_nodes.copy(),
            queue_state=[],
            message="A* algorithm completed - no path found to target"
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
        return ("A* algorithm combines Dijkstra's algorithm with a heuristic "
                "function to guide the search towards the target, often finding "
                "optimal paths more efficiently than Dijkstra's algorithm alone.")
        
    def _get_suitable_for(self) -> List[str]:
        return [
            "Weighted graphs with non-negative weights",
            "Heuristic-guided pathfinding",
            "Game AI pathfinding",
            "Robotics navigation",
            "GPS navigation with heuristics"
        ]
        
    def _get_limitations(self) -> List[str]:
        return [
            "Requires admissible heuristic function",
            "Cannot handle negative edge weights",
            "Heuristic quality affects performance",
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
