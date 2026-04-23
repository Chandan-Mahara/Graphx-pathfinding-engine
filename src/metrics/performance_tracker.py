"""
Performance Tracker - Track and analyze algorithm performance metrics.

This module provides comprehensive performance tracking for pathfinding
algorithms, including execution time, memory usage, and efficiency metrics.
"""

import time
import psutil
import os
from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass, field
import logging

logger = logging.getLogger(__name__)


@dataclass
class PerformanceSnapshot:
    """Snapshot of performance metrics at a specific point in time."""
    timestamp: float
    execution_time: float
    memory_usage: int  # in bytes
    cpu_usage: float   # percentage
    nodes_visited: int
    edges_explored: int
    queue_size: int
    step_number: int
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for serialization."""
        return {
            'timestamp': self.timestamp,
            'execution_time': self.execution_time,
            'memory_usage': self.memory_usage,
            'cpu_usage': self.cpu_usage,
            'nodes_visited': self.nodes_visited,
            'edges_explored': self.edges_explored,
            'queue_size': self.queue_size,
            'step_number': self.step_number
        }


@dataclass
class AlgorithmPerformanceProfile:
    """Complete performance profile for an algorithm execution."""
    algorithm_name: str
    graph_size: int
    graph_edges: int
    graph_density: float
    start_time: float
    end_time: float
    total_execution_time: float
    peak_memory_usage: int
    average_memory_usage: int
    peak_cpu_usage: float
    average_cpu_usage: float
    total_nodes_visited: int
    total_edges_explored: int
    path_found: bool
    path_length: int
    path_cost: Optional[float]
    snapshots: List[PerformanceSnapshot] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for serialization."""
        return {
            'algorithm_name': self.algorithm_name,
            'graph_size': self.graph_size,
            'graph_edges': self.graph_edges,
            'graph_density': self.graph_density,
            'start_time': self.start_time,
            'end_time': self.end_time,
            'total_execution_time': self.total_execution_time,
            'peak_memory_usage': self.peak_memory_usage,
            'average_memory_usage': self.average_memory_usage,
            'peak_cpu_usage': self.peak_cpu_usage,
            'average_cpu_usage': self.average_cpu_usage,
            'total_nodes_visited': self.total_nodes_visited,
            'total_edges_explored': self.total_edges_explored,
            'path_found': self.path_found,
            'path_length': self.path_length,
            'path_cost': self.path_cost,
            'snapshots': [snapshot.to_dict() for snapshot in self.snapshots]
        }


class PerformanceTracker:
    """
    Tracks and analyzes performance metrics for algorithm execution.
    
    Provides comprehensive performance monitoring including execution time,
    memory usage, CPU usage, and algorithm-specific metrics.
    """
    
    def __init__(self):
        """Initialize the performance tracker."""
        self.current_profile: Optional[AlgorithmPerformanceProfile] = None
        self.process = psutil.Process(os.getpid())
        self.baseline_memory = self.process.memory_info().rss
        
    def start_tracking(self, algorithm_name: str, graph_manager) -> None:
        """
        Start tracking performance for an algorithm execution.
        
        Args:
            algorithm_name: Name of the algorithm being executed
            graph_manager: GraphManager instance for graph metrics
        """
        graph_info = graph_manager.get_graph_info()
        
        self.current_profile = AlgorithmPerformanceProfile(
            algorithm_name=algorithm_name,
            graph_size=graph_info['num_nodes'],
            graph_edges=graph_info['num_edges'],
            graph_density=graph_info['density'],
            start_time=time.time(),
            end_time=0.0,
            total_execution_time=0.0,
            peak_memory_usage=0,
            average_memory_usage=0,
            peak_cpu_usage=0.0,
            average_cpu_usage=0.0,
            total_nodes_visited=0,
            total_edges_explored=0,
            path_found=False,
            path_length=0,
            path_cost=None
        )
        
        logger.info(f"Started performance tracking for {algorithm_name}")
        
    def take_snapshot(self, step_number: int, nodes_visited: int, 
                     edges_explored: int, queue_size: int = 0) -> None:
        """
        Take a performance snapshot at the current moment.
        
        Args:
            step_number: Current algorithm step number
            nodes_visited: Number of nodes visited so far
            edges_explored: Number of edges explored so far
            queue_size: Current size of algorithm queue/stack
        """
        if not self.current_profile:
            return
            
        current_time = time.time()
        execution_time = current_time - self.current_profile.start_time
        
        # Get current system metrics
        memory_info = self.process.memory_info()
        memory_usage = memory_info.rss - self.baseline_memory
        cpu_usage = self.process.cpu_percent()
        
        snapshot = PerformanceSnapshot(
            timestamp=current_time,
            execution_time=execution_time,
            memory_usage=memory_usage,
            cpu_usage=cpu_usage,
            nodes_visited=nodes_visited,
            edges_explored=edges_explored,
            queue_size=queue_size,
            step_number=step_number
        )
        
        self.current_profile.snapshots.append(snapshot)
        
        # Update peak metrics
        self.current_profile.peak_memory_usage = max(
            self.current_profile.peak_memory_usage, memory_usage
        )
        self.current_profile.peak_cpu_usage = max(
            self.current_profile.peak_cpu_usage, cpu_usage
        )
        
        # Update totals
        self.current_profile.total_nodes_visited = nodes_visited
        self.current_profile.total_edges_explored = edges_explored
        
    def finish_tracking(self, algorithm_result) -> AlgorithmPerformanceProfile:
        """
        Finish tracking and return the complete performance profile.
        
        Args:
            algorithm_result: AlgorithmResult from algorithm execution
            
        Returns:
            Complete AlgorithmPerformanceProfile
        """
        if not self.current_profile:
            return None
            
        self.current_profile.end_time = time.time()
        self.current_profile.total_execution_time = (
            self.current_profile.end_time - self.current_profile.start_time
        )
        
        # Update final metrics
        self.current_profile.path_found = algorithm_result.success
        self.current_profile.path_length = algorithm_result.path_length
        self.current_profile.path_cost = algorithm_result.total_cost
        
        # Calculate average metrics
        if self.current_profile.snapshots:
            self.current_profile.average_memory_usage = sum(
                s.memory_usage for s in self.current_profile.snapshots
            ) / len(self.current_profile.snapshots)
            
            self.current_profile.average_cpu_usage = sum(
                s.cpu_usage for s in self.current_profile.snapshots
            ) / len(self.current_profile.snapshots)
        
        profile = self.current_profile
        self.current_profile = None
        
        logger.info(f"Finished performance tracking for {profile.algorithm_name}")
        return profile
        
    def get_current_metrics(self) -> Optional[Dict[str, Any]]:
        """
        Get current performance metrics without taking a snapshot.
        
        Returns:
            Dictionary of current metrics or None if not tracking
        """
        if not self.current_profile:
            return None
            
        current_time = time.time()
        execution_time = current_time - self.current_profile.start_time
        
        memory_info = self.process.memory_info()
        memory_usage = memory_info.rss - self.baseline_memory
        cpu_usage = self.process.cpu_percent()
        
        return {
            'execution_time': execution_time,
            'memory_usage': memory_usage,
            'cpu_usage': cpu_usage,
            'nodes_visited': self.current_profile.total_nodes_visited,
            'edges_explored': self.current_profile.total_edges_explored
        }
        
    def calculate_efficiency_metrics(self, profile: AlgorithmPerformanceProfile) -> Dict[str, float]:
        """
        Calculate efficiency metrics for a performance profile.
        
        Args:
            profile: AlgorithmPerformanceProfile to analyze
            
        Returns:
            Dictionary of efficiency metrics
        """
        metrics = {}
        
        # Time efficiency
        if profile.total_nodes_visited > 0:
            metrics['time_per_node'] = profile.total_execution_time / profile.total_nodes_visited
        else:
            metrics['time_per_node'] = 0.0
            
        # Memory efficiency
        if profile.graph_size > 0:
            metrics['memory_per_node'] = profile.average_memory_usage / profile.graph_size
        else:
            metrics['memory_per_node'] = 0.0
            
        # Path efficiency
        if profile.path_found and profile.path_length > 0:
            metrics['path_efficiency'] = profile.path_length / profile.total_nodes_visited
        else:
            metrics['path_efficiency'] = 0.0
            
        # Exploration efficiency
        if profile.graph_edges > 0:
            metrics['exploration_ratio'] = profile.total_edges_explored / profile.graph_edges
        else:
            metrics['exploration_ratio'] = 0.0
            
        # Cost efficiency
        if profile.path_found and profile.path_cost is not None and profile.path_cost > 0:
            metrics['cost_efficiency'] = profile.path_cost / profile.total_execution_time
        else:
            metrics['cost_efficiency'] = 0.0
            
        return metrics
        
    def compare_profiles(self, profiles: List[AlgorithmPerformanceProfile]) -> Dict[str, Any]:
        """
        Compare multiple performance profiles.
        
        Args:
            profiles: List of AlgorithmPerformanceProfile objects
            
        Returns:
            Dictionary containing comparison results
        """
        if not profiles:
            return {}
            
        comparison = {
            'fastest_algorithm': None,
            'most_memory_efficient': None,
            'most_nodes_efficient': None,
            'best_path_finder': None,
            'overall_winner': None
        }
        
        # Find fastest algorithm
        fastest_time = min(profile.total_execution_time for profile in profiles)
        comparison['fastest_algorithm'] = next(
            profile.algorithm_name for profile in profiles 
            if profile.total_execution_time == fastest_time
        )
        
        # Find most memory efficient
        min_memory = min(profile.average_memory_usage for profile in profiles)
        comparison['most_memory_efficient'] = next(
            profile.algorithm_name for profile in profiles 
            if profile.average_memory_usage == min_memory
        )
        
        # Find most nodes efficient (fewest nodes visited for same result)
        successful_profiles = [p for p in profiles if p.path_found]
        if successful_profiles:
            min_nodes = min(profile.total_nodes_visited for profile in successful_profiles)
            comparison['most_nodes_efficient'] = next(
                profile.algorithm_name for profile in successful_profiles 
                if profile.total_nodes_visited == min_nodes
            )
            
            # Find best path finder (lowest cost)
            min_cost = min(profile.path_cost for profile in successful_profiles 
                          if profile.path_cost is not None)
            comparison['best_path_finder'] = next(
                profile.algorithm_name for profile in successful_profiles 
                if profile.path_cost == min_cost
            )
        
        # Calculate overall scores
        scores = {}
        for profile in profiles:
            score = 0
            
            # Time score (inverse of execution time)
            if profile.total_execution_time > 0:
                score += 1.0 / profile.total_execution_time
                
            # Memory score (inverse of memory usage)
            if profile.average_memory_usage > 0:
                score += 1.0 / profile.average_memory_usage
                
            # Success score
            if profile.path_found:
                score += 10.0
                
            # Path quality score
            if profile.path_found and profile.path_cost is not None:
                score += 1.0 / profile.path_cost
                
            scores[profile.algorithm_name] = score
            
        if scores:
            comparison['overall_winner'] = max(scores, key=scores.get)
            
        return comparison
        
    def export_profile(self, profile: AlgorithmPerformanceProfile, filepath: str) -> None:
        """
        Export performance profile to file.
        
        Args:
            profile: AlgorithmPerformanceProfile to export
            filepath: Path to save the profile
        """
        import json
        
        with open(filepath, 'w') as f:
            json.dump(profile.to_dict(), f, indent=2)
            
        logger.info(f"Exported performance profile to {filepath}")
        
    def import_profile(self, filepath: str) -> AlgorithmPerformanceProfile:
        """
        Import performance profile from file.
        
        Args:
            filepath: Path to the profile file
            
        Returns:
            AlgorithmPerformanceProfile object
        """
        import json
        
        with open(filepath, 'r') as f:
            data = json.load(f)
            
        # Reconstruct snapshots
        snapshots = [PerformanceSnapshot(**snapshot_data) 
                    for snapshot_data in data['snapshots']]
        
        # Create profile
        profile = AlgorithmPerformanceProfile(
            algorithm_name=data['algorithm_name'],
            graph_size=data['graph_size'],
            graph_edges=data['graph_edges'],
            graph_density=data['graph_density'],
            start_time=data['start_time'],
            end_time=data['end_time'],
            total_execution_time=data['total_execution_time'],
            peak_memory_usage=data['peak_memory_usage'],
            average_memory_usage=data['average_memory_usage'],
            peak_cpu_usage=data['peak_cpu_usage'],
            average_cpu_usage=data['average_cpu_usage'],
            total_nodes_visited=data['total_nodes_visited'],
            total_edges_explored=data['total_edges_explored'],
            path_found=data['path_found'],
            path_length=data['path_length'],
            path_cost=data['path_cost'],
            snapshots=snapshots
        )
        
        logger.info(f"Imported performance profile from {filepath}")
        return profile
