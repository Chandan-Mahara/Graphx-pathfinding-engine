"""
Unit tests for PerformanceTracker class.

Tests performance tracking, metrics collection, and analysis functionality.
"""

import pytest
import time
from src.graph.graph_manager import GraphManager
from src.metrics.performance_tracker import PerformanceTracker, PerformanceSnapshot, AlgorithmPerformanceProfile


class TestPerformanceSnapshot:
    """Test cases for PerformanceSnapshot class."""
    
    def test_initialization(self):
        """Test PerformanceSnapshot initialization."""
        snapshot = PerformanceSnapshot(
            timestamp=1234567890.0,
            execution_time=1.5,
            memory_usage=1024,
            cpu_usage=50.0,
            nodes_visited=10,
            edges_explored=15,
            queue_size=5,
            step_number=1
        )
        
        assert snapshot.timestamp == 1234567890.0
        assert snapshot.execution_time == 1.5
        assert snapshot.memory_usage == 1024
        assert snapshot.cpu_usage == 50.0
        assert snapshot.nodes_visited == 10
        assert snapshot.edges_explored == 15
        assert snapshot.queue_size == 5
        assert snapshot.step_number == 1
        
    def test_to_dict(self):
        """Test converting snapshot to dictionary."""
        snapshot = PerformanceSnapshot(
            timestamp=1234567890.0,
            execution_time=1.5,
            memory_usage=1024,
            cpu_usage=50.0,
            nodes_visited=10,
            edges_explored=15,
            queue_size=5,
            step_number=1
        )
        
        data = snapshot.to_dict()
        
        assert isinstance(data, dict)
        assert data['timestamp'] == 1234567890.0
        assert data['execution_time'] == 1.5
        assert data['memory_usage'] == 1024
        assert data['cpu_usage'] == 50.0
        assert data['nodes_visited'] == 10
        assert data['edges_explored'] == 15
        assert data['queue_size'] == 5
        assert data['step_number'] == 1


class TestAlgorithmPerformanceProfile:
    """Test cases for AlgorithmPerformanceProfile class."""
    
    def test_initialization(self):
        """Test AlgorithmPerformanceProfile initialization."""
        profile = AlgorithmPerformanceProfile(
            algorithm_name="Test Algorithm",
            graph_size=10,
            graph_edges=15,
            graph_density=0.3,
            start_time=1234567890.0,
            end_time=1234567891.0,
            total_execution_time=1.0,
            peak_memory_usage=2048,
            average_memory_usage=1024,
            peak_cpu_usage=75.0,
            average_cpu_usage=50.0,
            total_nodes_visited=8,
            total_edges_explored=12,
            path_found=True,
            path_length=5,
            path_cost=10.0
        )
        
        assert profile.algorithm_name == "Test Algorithm"
        assert profile.graph_size == 10
        assert profile.graph_edges == 15
        assert profile.graph_density == 0.3
        assert profile.start_time == 1234567890.0
        assert profile.end_time == 1234567891.0
        assert profile.total_execution_time == 1.0
        assert profile.peak_memory_usage == 2048
        assert profile.average_memory_usage == 1024
        assert profile.peak_cpu_usage == 75.0
        assert profile.average_cpu_usage == 50.0
        assert profile.total_nodes_visited == 8
        assert profile.total_edges_explored == 12
        assert profile.path_found is True
        assert profile.path_length == 5
        assert profile.path_cost == 10.0
        
    def test_to_dict(self):
        """Test converting profile to dictionary."""
        profile = AlgorithmPerformanceProfile(
            algorithm_name="Test Algorithm",
            graph_size=10,
            graph_edges=15,
            graph_density=0.3,
            start_time=1234567890.0,
            end_time=1234567891.0,
            total_execution_time=1.0,
            peak_memory_usage=2048,
            average_memory_usage=1024,
            peak_cpu_usage=75.0,
            average_cpu_usage=50.0,
            total_nodes_visited=8,
            total_edges_explored=12,
            path_found=True,
            path_length=5,
            path_cost=10.0
        )
        
        data = profile.to_dict()
        
        assert isinstance(data, dict)
        assert data['algorithm_name'] == "Test Algorithm"
        assert data['graph_size'] == 10
        assert data['graph_edges'] == 15
        assert data['graph_density'] == 0.3
        assert data['start_time'] == 1234567890.0
        assert data['end_time'] == 1234567891.0
        assert data['total_execution_time'] == 1.0
        assert data['peak_memory_usage'] == 2048
        assert data['average_memory_usage'] == 1024
        assert data['peak_cpu_usage'] == 75.0
        assert data['average_cpu_usage'] == 50.0
        assert data['total_nodes_visited'] == 8
        assert data['total_edges_explored'] == 12
        assert data['path_found'] is True
        assert data['path_length'] == 5
        assert data['path_cost'] == 10.0


class TestPerformanceTracker:
    """Test cases for PerformanceTracker class."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.tracker = PerformanceTracker()
        self.graph_manager = GraphManager()
        
    def test_initialization(self):
        """Test PerformanceTracker initialization."""
        assert self.tracker.current_profile is None
        assert self.tracker.baseline_memory > 0
        
    def test_start_tracking(self):
        """Test starting performance tracking."""
        # Create test graph
        self.graph_manager.add_node("A")
        self.graph_manager.add_node("B")
        self.graph_manager.add_edge("A", "B", weight=1)
        
        self.tracker.start_tracking("Test Algorithm", self.graph_manager)
        
        assert self.tracker.current_profile is not None
        assert self.tracker.current_profile.algorithm_name == "Test Algorithm"
        assert self.tracker.current_profile.graph_size == 2
        assert self.tracker.current_profile.graph_edges == 1
        
    def test_take_snapshot(self):
        """Test taking performance snapshots."""
        # Start tracking
        self.graph_manager.add_node("A")
        self.tracker.start_tracking("Test Algorithm", self.graph_manager)
        
        # Take snapshot
        self.tracker.take_snapshot(step_number=1, nodes_visited=5, edges_explored=8, queue_size=3)
        
        assert len(self.tracker.current_profile.snapshots) == 1
        snapshot = self.tracker.current_profile.snapshots[0]
        assert snapshot.step_number == 1
        assert snapshot.nodes_visited == 5
        assert snapshot.edges_explored == 8
        assert snapshot.queue_size == 3
        
    def test_finish_tracking(self):
        """Test finishing performance tracking."""
        # Start tracking
        self.graph_manager.add_node("A")
        self.tracker.start_tracking("Test Algorithm", self.graph_manager)
        
        # Take some snapshots
        self.tracker.take_snapshot(1, 5, 8, 3)
        self.tracker.take_snapshot(2, 10, 15, 2)
        
        # Mock algorithm result
        class MockResult:
            def __init__(self):
                self.success = True
                self.path = ["A", "B", "C"]
                self.total_cost = 5.0
                
        result = MockResult()
        profile = self.tracker.finish_tracking(result)
        
        assert profile is not None
        assert profile.algorithm_name == "Test Algorithm"
        assert profile.path_found is True
        assert profile.path_length == 3
        assert profile.path_cost == 5.0
        assert len(profile.snapshots) == 2
        assert self.tracker.current_profile is None
        
    def test_get_current_metrics(self):
        """Test getting current metrics."""
        # Start tracking
        self.graph_manager.add_node("A")
        self.tracker.start_tracking("Test Algorithm", self.graph_manager)
        
        # Take snapshot
        self.tracker.take_snapshot(1, 5, 8, 3)
        
        metrics = self.tracker.get_current_metrics()
        
        assert metrics is not None
        assert 'execution_time' in metrics
        assert 'memory_usage' in metrics
        assert 'cpu_usage' in metrics
        assert 'nodes_visited' in metrics
        assert 'edges_explored' in metrics
        
    def test_get_current_metrics_no_tracking(self):
        """Test getting current metrics when not tracking."""
        metrics = self.tracker.get_current_metrics()
        
        assert metrics is None
        
    def test_calculate_efficiency_metrics(self):
        """Test calculating efficiency metrics."""
        profile = AlgorithmPerformanceProfile(
            algorithm_name="Test Algorithm",
            graph_size=10,
            graph_edges=15,
            graph_density=0.3,
            start_time=1234567890.0,
            end_time=1234567891.0,
            total_execution_time=1.0,
            peak_memory_usage=2048,
            average_memory_usage=1024,
            peak_cpu_usage=75.0,
            average_cpu_usage=50.0,
            total_nodes_visited=8,
            total_edges_explored=12,
            path_found=True,
            path_length=5,
            path_cost=10.0
        )
        
        metrics = self.tracker.calculate_efficiency_metrics(profile)
        
        assert isinstance(metrics, dict)
        assert 'time_per_node' in metrics
        assert 'memory_per_node' in metrics
        assert 'path_efficiency' in metrics
        assert 'exploration_ratio' in metrics
        assert 'cost_efficiency' in metrics
        
        # Check specific calculations
        assert metrics['time_per_node'] == 1.0 / 8  # execution_time / nodes_visited
        assert metrics['memory_per_node'] == 1024 / 10  # average_memory / graph_size
        assert metrics['path_efficiency'] == 5 / 8  # path_length / nodes_visited
        assert metrics['exploration_ratio'] == 12 / 15  # edges_explored / graph_edges
        assert metrics['cost_efficiency'] == 10.0 / 1.0  # path_cost / execution_time
        
    def test_compare_profiles(self):
        """Test comparing multiple performance profiles."""
        profile1 = AlgorithmPerformanceProfile(
            algorithm_name="Algorithm 1",
            graph_size=10,
            graph_edges=15,
            graph_density=0.3,
            start_time=1234567890.0,
            end_time=1234567891.0,
            total_execution_time=1.0,
            peak_memory_usage=2048,
            average_memory_usage=1024,
            peak_cpu_usage=75.0,
            average_cpu_usage=50.0,
            total_nodes_visited=8,
            total_edges_explored=12,
            path_found=True,
            path_length=5,
            path_cost=10.0
        )
        
        profile2 = AlgorithmPerformanceProfile(
            algorithm_name="Algorithm 2",
            graph_size=10,
            graph_edges=15,
            graph_density=0.3,
            start_time=1234567890.0,
            end_time=1234567892.0,
            total_execution_time=2.0,
            peak_memory_usage=1024,
            average_memory_usage=512,
            peak_cpu_usage=50.0,
            average_cpu_usage=25.0,
            total_nodes_visited=6,
            total_edges_explored=10,
            path_found=True,
            path_length=4,
            path_cost=8.0
        )
        
        comparison = self.tracker.compare_profiles([profile1, profile2])
        
        assert isinstance(comparison, dict)
        assert 'fastest_algorithm' in comparison
        assert 'most_memory_efficient' in comparison
        assert 'most_nodes_efficient' in comparison
        assert 'best_path_finder' in comparison
        assert 'overall_winner' in comparison
        
        # Algorithm 1 should be fastest (1.0s vs 2.0s)
        assert comparison['fastest_algorithm'] == "Algorithm 1"
        
        # Algorithm 2 should be most memory efficient (512 vs 1024)
        assert comparison['most_memory_efficient'] == "Algorithm 2"
        
        # Algorithm 2 should be most nodes efficient (6 vs 8)
        assert comparison['most_nodes_efficient'] == "Algorithm 2"
        
        # Algorithm 2 should be best path finder (8.0 vs 10.0 cost)
        assert comparison['best_path_finder'] == "Algorithm 2"
