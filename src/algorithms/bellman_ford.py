

from typing import List, Dict, Optional, Tuple
from .base_algorithm import BaseAlgorithm, AlgorithmResult, AlgorithmStep, StepType
import logging

logger = logging.getLogger(__name__)


class BellmanFordAlgorithm(BaseAlgorithm):
  
    
    @property
    def name(self) -> str:
        return "Bellman-Ford Algorithm"
        
    @property
    def time_complexity(self) -> str:
        return "O(V * E)"
        
    @property
    def space_complexity(self) -> str:
        return "O(V)"
        
    def _execute_algorithm(self) -> AlgorithmResult:
        """Execute Bellman-Ford algorithm."""
        source, target = self.graph_manager.get_source_target()
        if not source or not target:
            return self._create_error_result("Source and target nodes must be set")
        
        distances = {node: float('inf') for node in self.graph_manager.get_nodes()}
        distances[source] = 0
        previous_nodes = {node: None for node in self.graph_manager.get_nodes()}
        
        nodes_visited = 0
        edges_explored = 0
        num_nodes = len(self.graph_manager.get_nodes())
        processed_nodes = set()
        
        self._add_step(self._create_step(
            StepType.NODE_SELECTED,
            current_node=source,
            visited_nodes=[source],
            distances=distances.copy(),
            previous_nodes=previous_nodes.copy(),
            queue_state=[],
            message=f"Starting Bellman-Ford algorithm from source node '{source}'"
        ))
        
        # Count source node as visited
        nodes_visited = 1
        processed_nodes.add(source)
    
        for iteration in range(num_nodes - 1):
            self._add_step(self._create_step(
                StepType.QUEUE_UPDATED,
                visited_nodes=list(processed_nodes),
                distances=distances.copy(),
                previous_nodes=previous_nodes.copy(),
                queue_state=[],
                message=f"Bellman-Ford iteration {iteration + 1}/{num_nodes - 1}"
            ))
            
            edges_relaxed_this_iteration = 0
            
            for u, v, data in self.graph_manager.get_edges():
                edges_explored += 1
                edge_weight = data.get('weight', 1.0)
                
                if distances[u] != float('inf') and distances[u] + edge_weight < distances[v]:
                    old_distance = distances[v]
                    distances[v] = distances[u] + edge_weight
                    previous_nodes[v] = u
                    edges_relaxed_this_iteration += 1
                    
                    # Count nodes when they are processed (distance updated)
                    if v not in processed_nodes:
                        nodes_visited += 1
                        processed_nodes.add(v)
                    
                    self._add_step(self._create_step(
                        StepType.EDGE_RELAXED,
                        current_node=u,
                        visited_nodes=list(processed_nodes),
                        distances=distances.copy(),
                        previous_nodes=previous_nodes.copy(),
                        queue_state=[],
                        edge_processed=(u, v),
                        message=f"Relaxed edge {u} -> {v}: {old_distance} -> {distances[v]}"
                    ))
                        
            if edges_relaxed_this_iteration == 0:
                self._add_step(self._create_step(
                    StepType.ALGORITHM_COMPLETE,
                    visited_nodes=[],
                    distances=distances.copy(),
                    previous_nodes=previous_nodes.copy(),
                    queue_state=[],
                    message="No more edge relaxations possible - algorithm converged"
                ))
                break
        
    
        negative_cycle_detected = False
        negative_cycle_nodes = []
        
        for u, v, data in self.graph_manager.get_edges():
            edge_weight = data.get('weight', 1.0)
            if distances[u] != float('inf') and distances[u] + edge_weight < distances[v]:
                negative_cycle_detected = True
                negative_cycle_nodes.append((u, v))
                
                self._add_step(self._create_step(
                    StepType.NEGATIVE_CYCLE_DETECTED,
                    current_node=u,
                    visited_nodes=[],
                    distances=distances.copy(),
                    previous_nodes=previous_nodes.copy(),
                    queue_state=[],
                    edge_processed=(u, v),
                    message=f"Negative cycle detected: edge {u} -> {v} can still be relaxed"
                ))
        
        if negative_cycle_detected:
            return AlgorithmResult(
                algorithm_name=self.name,
                path=None,
                total_cost=None,
                execution_time=0.0,
                steps=self.steps,
                nodes_visited=nodes_visited,
                edges_explored=edges_explored,
                memory_usage=num_nodes,
                success=False,
                error_message="Negative cycle detected in graph",
                negative_cycle_detected=True
            )
        
        
        if distances[target] == float('inf'):
            self._add_step(self._create_step(
                StepType.ALGORITHM_COMPLETE,
                visited_nodes=[],
                distances=distances.copy(),
                previous_nodes=previous_nodes.copy(),
                queue_state=[],
                message="No path found to target node"
            ))
            
            return AlgorithmResult(
                algorithm_name=self.name,
                path=None,
                total_cost=None,
                execution_time=0.0,
                steps=self.steps,
                nodes_visited=nodes_visited,
                edges_explored=edges_explored,
                memory_usage=num_nodes,
                success=False,
                error_message="No path found from source to target"
            )
        
        
        path = self._reconstruct_path(previous_nodes, source, target)
        total_cost = distances[target]
        
        self._add_step(self._create_step(
            StepType.PATH_FOUND,
            current_node=target,
            visited_nodes=[],
            distances=distances.copy(),
            previous_nodes=previous_nodes.copy(),
            queue_state=[],
            path_found=path,
            message=f"Shortest path found to target '{target}' with cost {total_cost}"
        ))
        
        return AlgorithmResult(
            algorithm_name=self.name,
            path=path,
            total_cost=total_cost,
            execution_time=0.0,  
            steps=self.steps,
            nodes_visited=nodes_visited,
            edges_explored=edges_explored,
            memory_usage=num_nodes,
            success=True
        )
        
    def _get_description(self) -> str:
        return ("Bellman-Ford algorithm finds shortest paths from a source "
                "node to all other nodes, even with negative edge weights. "
                "It can also detect negative cycles in the graph.")
        
    def _get_suitable_for(self) -> List[str]:
        return [
            "Graphs with negative edge weights",
            "Negative cycle detection",
            "Single-source shortest path",
            "Network routing with negative costs",
            "Financial modeling"
        ]
        
    def _get_limitations(self) -> List[str]:
        return [
            "Higher time complexity than Dijkstra's",
            "Cannot find shortest path if negative cycle exists",
            "Requires directed graph",
            "Less efficient for graphs without negative weights"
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
