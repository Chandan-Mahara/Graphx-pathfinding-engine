

from abc import ABC, abstractmethod
from typing import List, Dict, Optional, Any, Tuple
from dataclasses import dataclass
from enum import Enum
import time
import logging

logger = logging.getLogger(__name__)


class StepType(Enum):
    """Types of algorithm steps for visualization."""
    NODE_SELECTED = "node_selected"
    EDGE_RELAXED = "edge_relaxed"
    DISTANCE_UPDATED = "distance_updated"
    QUEUE_UPDATED = "queue_updated"
    PATH_FOUND = "path_found"
    ALGORITHM_COMPLETE = "algorithm_complete"
    NEGATIVE_CYCLE_DETECTED = "negative_cycle_detected"


@dataclass
class AlgorithmStep:
    """
    Represents a single step in algorithm execution.
    
    This class captures the state of the algorithm at each step,
    including which nodes were processed, queue states, and
    distance updates for visualization purposes.
    """
    step_number: int
    step_type: StepType
    current_node: Optional[str] = None
    visited_nodes: List[str] = None
    distances: Dict[str, float] = None
    previous_nodes: Dict[str, Optional[str]] = None
    queue_state: List[Tuple[str, float]] = None  # (node, priority/distance)
    edge_processed: Optional[Tuple[str, str]] = None
    path_found: Optional[List[str]] = None
    message: str = ""
    execution_time: float = 0.0
    
    def __post_init__(self):
        if self.visited_nodes is None:
            self.visited_nodes = []
        if self.distances is None:
            self.distances = {}
        if self.previous_nodes is None:
            self.previous_nodes = {}
        if self.queue_state is None:
            self.queue_state = []


@dataclass
class AlgorithmResult:
    """
    Complete result of algorithm execution.
    
    Contains the final path, execution statistics, and all
    intermediate steps for visualization and analysis.
    """
    algorithm_name: str
    path: Optional[List[str]]
    total_cost: Optional[float]
    execution_time: float
    steps: List[AlgorithmStep]
    nodes_visited: int
    edges_explored: int
    memory_usage: int  # Approximate memory usage
    success: bool
    error_message: Optional[str] = None
    negative_cycle_detected: bool = False
    
    @property
    def path_length(self) -> int:
        """Get the length of the found path."""
        return len(self.path) if self.path else 0
        
    @property
    def efficiency_ratio(self) -> float:
        """Calculate efficiency ratio (path length / nodes visited)."""
        if self.nodes_visited == 0:
            return 0.0
        return self.path_length / self.nodes_visited


class BaseAlgorithm(ABC):
    """
    Abstract base class for all pathfinding algorithms.
    
    Provides common functionality and defines the interface that
    all algorithms must implement for consistent behavior and
    visualization support.
    """
    
    def __init__(self, graph_manager):
        """
        Initialize the algorithm.
        
        Args:
            graph_manager: GraphManager instance containing the graph
        """
        self.graph_manager = graph_manager
        self.graph = graph_manager.graph
        self.steps = []
        self.start_time = None
        self.end_time = None
        
    @property
    @abstractmethod
    def name(self) -> str:
        """Get the name of the algorithm."""
        pass
        
    @property
    @abstractmethod
    def time_complexity(self) -> str:
        """Get the time complexity of the algorithm."""
        pass
        
    @property
    @abstractmethod
    def space_complexity(self) -> str:
        """Get the space complexity of the algorithm."""
        pass
        
    @abstractmethod
    def _execute_algorithm(self) -> AlgorithmResult:
        """
        Execute the specific algorithm implementation.
        
        Returns:
            AlgorithmResult containing the execution results
        """
        pass
        
    def execute(self, step_by_step: bool = False) -> AlgorithmResult:
        """
        Execute the algorithm with optional step-by-step mode.
        
        Args:
            step_by_step: Whether to capture detailed steps
            
        Returns:
            AlgorithmResult containing the execution results
        """
        self.start_time = time.time()
        self.steps = []
        
        try:
            # Validate graph for this algorithm
            from ..graph.graph_validator import GraphValidator
            is_valid, errors = GraphValidator.validate_graph_for_algorithm(
                self.graph_manager, self.name.lower().replace(' ', '_')
            )
            
            if not is_valid:
                return AlgorithmResult(
                    algorithm_name=self.name,
                    path=None,
                    total_cost=None,
                    execution_time=0.0,
                    steps=[],
                    nodes_visited=0,
                    edges_explored=0,
                    memory_usage=0,
                    success=False,
                    error_message=f"Graph validation failed: {', '.join(errors)}"
                )
                
            # Execute the algorithm
            result = self._execute_algorithm()
            result.execution_time = time.time() - self.start_time
            
            return result
            
        except Exception as e:
            logger.error(f"Error executing {self.name}: {e}")
            return AlgorithmResult(
                algorithm_name=self.name,
                path=None,
                total_cost=None,
                execution_time=time.time() - self.start_time if self.start_time else 0.0,
                steps=self.steps,
                nodes_visited=0,
                edges_explored=0,
                memory_usage=0,
                success=False,
                error_message=str(e)
            )
            
    def _add_step(self, step: AlgorithmStep) -> None:
        """
        Add a step to the execution trace.
        
        Args:
            step: AlgorithmStep to add
        """
        step.execution_time = time.time() - self.start_time if self.start_time else 0.0
        self.steps.append(step)
        logger.debug(f"Step {step.step_number}: {step.step_type.value} - {step.message}")
        
    def _create_step(
        self,
        step_type: StepType,
        current_node: Optional[str] = None,
        message: str = "",
        **kwargs
    ) -> AlgorithmStep:
        """
        Create a new algorithm step.
        
        Args:
            step_type: Type of step
            current_node: Currently processed node
            message: Description of the step
            **kwargs: Additional step data
            
        Returns:
            AlgorithmStep instance
        """
        return AlgorithmStep(
            step_number=len(self.steps) + 1,
            step_type=step_type,
            current_node=current_node,
            message=message,
            **kwargs
        )
        
    def _reconstruct_path(self, previous_nodes: Dict[str, Optional[str]], 
                         source: str, target: str) -> Optional[List[str]]:
        """
        Reconstruct path from previous nodes dictionary.
        
        Args:
            previous_nodes: Dictionary mapping nodes to their predecessors
            source: Source node
            target: Target node
            
        Returns:
            List of nodes forming the path, or None if no path exists
        """
        if target not in previous_nodes or previous_nodes[target] is None:
            return None
            
        path = []
        current = target
        
        while current is not None:
            path.append(current)
            current = previous_nodes.get(current)
            
        path.reverse()
        
        # Verify path starts from source
        if path and path[0] == source:
            return path
        else:
            return None
            
    def _calculate_path_cost(self, path: List[str]) -> float:
        """
        Calculate total cost of a path.
        
        Args:
            path: List of nodes forming the path
            
        Returns:
            Total cost of the path
        """
        if not path or len(path) < 2:
            return 0.0
            
        total_cost = 0.0
        for i in range(len(path) - 1):
            u, v = path[i], path[i + 1]
            weight = self.graph_manager.get_edge_weight(u, v)
            if weight is not None:
                total_cost += weight
                
        return total_cost
        
    def get_algorithm_info(self) -> Dict[str, Any]:
        """
        Get information about the algorithm.
        
        Returns:
            Dictionary containing algorithm information
        """
        return {
            'name': self.name,
            'time_complexity': self.time_complexity,
            'space_complexity': self.space_complexity,
            'description': self._get_description(),
            'suitable_for': self._get_suitable_for(),
            'limitations': self._get_limitations()
        }
        
    def _get_description(self) -> str:
        """Get algorithm description. Override in subclasses."""
        return f"Implementation of {self.name} algorithm"
        
    def _get_suitable_for(self) -> List[str]:
        """Get list of suitable use cases. Override in subclasses."""
        return ["General pathfinding"]
        
    def _get_limitations(self) -> List[str]:
        """Get list of algorithm limitations. Override in subclasses."""
        return []
