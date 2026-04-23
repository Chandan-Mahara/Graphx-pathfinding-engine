"""
Unit tests for pathfinding algorithms.

Tests all implemented algorithms for correctness and edge cases.
"""

import pytest
from src.graph.graph_manager import GraphManager
from src.algorithms import (
    BFSAlgorithm, DFSAlgorithm, DijkstraAlgorithm,
    AStarAlgorithm, BellmanFordAlgorithm, FloydWarshallAlgorithm
)


class TestBFSAlgorithm:
    """Test cases for BFS algorithm."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.graph_manager = GraphManager(directed=True)
        
    def test_simple_path(self):
        """Test BFS on a simple path."""
        # Create simple path: A -> B -> C -> D
        self.graph_manager.add_node("A")
        self.graph_manager.add_node("B")
        self.graph_manager.add_node("C")
        self.graph_manager.add_node("D")
        self.graph_manager.add_edge("A", "B", weight=1)
        self.graph_manager.add_edge("B", "C", weight=1)
        self.graph_manager.add_edge("C", "D", weight=1)
        self.graph_manager.set_source_target("A", "D")
        
        algorithm = BFSAlgorithm(self.graph_manager)
        result = algorithm.execute()
        
        assert result.success is True
        assert result.path == ["A", "B", "C", "D"]
        assert result.total_cost == 3.0
        
    def test_no_path(self):
        """Test BFS when no path exists."""
        self.graph_manager.add_node("A")
        self.graph_manager.add_node("B")
        self.graph_manager.set_source_target("A", "B")
        
        algorithm = BFSAlgorithm(self.graph_manager)
        result = algorithm.execute()
        
        assert result.success is False
        assert result.path is None
        
    def test_same_source_target(self):
        """Test BFS with same source and target."""
        self.graph_manager.add_node("A")
        self.graph_manager.set_source_target("A", "A")
        
        algorithm = BFSAlgorithm(self.graph_manager)
        result = algorithm.execute()
        
        assert result.success is True
        assert result.path == ["A"]
        assert result.total_cost == 0.0


class TestDFSAlgorithm:
    """Test cases for DFS algorithm."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.graph_manager = GraphManager(directed=True)
        
    def test_simple_path(self):
        """Test DFS on a simple path."""
        # Create simple path: A -> B -> C -> D
        self.graph_manager.add_node("A")
        self.graph_manager.add_node("B")
        self.graph_manager.add_node("C")
        self.graph_manager.add_node("D")
        self.graph_manager.add_edge("A", "B", weight=1)
        self.graph_manager.add_edge("B", "C", weight=1)
        self.graph_manager.add_edge("C", "D", weight=1)
        self.graph_manager.set_source_target("A", "D")
        
        algorithm = DFSAlgorithm(self.graph_manager)
        result = algorithm.execute()
        
        assert result.success is True
        assert result.path == ["A", "B", "C", "D"]
        assert result.total_cost == 3.0
        
    def test_no_path(self):
        """Test DFS when no path exists."""
        self.graph_manager.add_node("A")
        self.graph_manager.add_node("B")
        self.graph_manager.set_source_target("A", "B")
        
        algorithm = DFSAlgorithm(self.graph_manager)
        result = algorithm.execute()
        
        assert result.success is False
        assert result.path is None


class TestDijkstraAlgorithm:
    """Test cases for Dijkstra algorithm."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.graph_manager = GraphManager(directed=True)
        
    def test_weighted_graph(self):
        """Test Dijkstra on a weighted graph."""
        # Create weighted graph
        self.graph_manager.add_node("A")
        self.graph_manager.add_node("B")
        self.graph_manager.add_node("C")
        self.graph_manager.add_node("D")
        self.graph_manager.add_edge("A", "B", weight=1)
        self.graph_manager.add_edge("A", "C", weight=4)
        self.graph_manager.add_edge("B", "C", weight=2)
        self.graph_manager.add_edge("B", "D", weight=5)
        self.graph_manager.add_edge("C", "D", weight=1)
        self.graph_manager.set_source_target("A", "D")
        
        algorithm = DijkstraAlgorithm(self.graph_manager)
        result = algorithm.execute()
        
        assert result.success is True
        assert result.path == ["A", "B", "C", "D"]
        assert result.total_cost == 4.0  # 1 + 2 + 1
        
    def test_negative_weights(self):
        """Test Dijkstra with negative weights (should fail)."""
        self.graph_manager.add_node("A")
        self.graph_manager.add_node("B")
        self.graph_manager.add_edge("A", "B", weight=-1)
        self.graph_manager.set_source_target("A", "B")
        
        algorithm = DijkstraAlgorithm(self.graph_manager)
        result = algorithm.execute()
        
        assert result.success is False
        assert "negative weights" in result.error_message.lower()


class TestAStarAlgorithm:
    """Test cases for A* algorithm."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.graph_manager = GraphManager(directed=True)
        
    def test_with_heuristic(self):
        """Test A* with heuristic function."""
        # Create grid-like graph
        self.graph_manager.add_node("(0,0)")
        self.graph_manager.add_node("(0,1)")
        self.graph_manager.add_node("(1,0)")
        self.graph_manager.add_node("(1,1)")
        self.graph_manager.add_edge("(0,0)", "(0,1)", weight=1)
        self.graph_manager.add_edge("(0,0)", "(1,0)", weight=1)
        self.graph_manager.add_edge("(0,1)", "(1,1)", weight=1)
        self.graph_manager.add_edge("(1,0)", "(1,1)", weight=1)
        
        # Set positions for heuristic
        self.graph_manager.set_node_position("(0,0)", 0, 0)
        self.graph_manager.set_node_position("(0,1)", 0, 1)
        self.graph_manager.set_node_position("(1,0)", 1, 0)
        self.graph_manager.set_node_position("(1,1)", 1, 1)
        
        self.graph_manager.set_source_target("(0,0)", "(1,1)")
        
        algorithm = AStarAlgorithm(self.graph_manager)
        result = algorithm.execute()
        
        assert result.success is True
        assert len(result.path) == 3  # Should find optimal path
        assert result.total_cost == 2.0


class TestBellmanFordAlgorithm:
    """Test cases for Bellman-Ford algorithm."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.graph_manager = GraphManager(directed=True)
        
    def test_negative_weights(self):
        """Test Bellman-Ford with negative weights."""
        self.graph_manager.add_node("A")
        self.graph_manager.add_node("B")
        self.graph_manager.add_node("C")
        self.graph_manager.add_edge("A", "B", weight=1)
        self.graph_manager.add_edge("B", "C", weight=-2)
        self.graph_manager.add_edge("A", "C", weight=4)
        self.graph_manager.set_source_target("A", "C")
        
        algorithm = BellmanFordAlgorithm(self.graph_manager)
        result = algorithm.execute()
        
        assert result.success is True
        assert result.path == ["A", "B", "C"]
        assert result.total_cost == -1.0  # 1 + (-2)
        
    def test_negative_cycle(self):
        """Test Bellman-Ford with negative cycle."""
        self.graph_manager.add_node("A")
        self.graph_manager.add_node("B")
        self.graph_manager.add_node("C")
        self.graph_manager.add_edge("A", "B", weight=1)
        self.graph_manager.add_edge("B", "C", weight=1)
        self.graph_manager.add_edge("C", "A", weight=-3)  # Negative cycle
        self.graph_manager.set_source_target("A", "C")
        
        algorithm = BellmanFordAlgorithm(self.graph_manager)
        result = algorithm.execute()
        
        assert result.success is False
        assert result.negative_cycle_detected is True


class TestFloydWarshallAlgorithm:
    """Test cases for Floyd-Warshall algorithm."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.graph_manager = GraphManager(directed=True)
        
    def test_all_pairs_shortest_path(self):
        """Test Floyd-Warshall for all-pairs shortest path."""
        self.graph_manager.add_node("A")
        self.graph_manager.add_node("B")
        self.graph_manager.add_node("C")
        self.graph_manager.add_edge("A", "B", weight=1)
        self.graph_manager.add_edge("B", "C", weight=2)
        self.graph_manager.add_edge("A", "C", weight=4)
        self.graph_manager.set_source_target("A", "C")
        
        algorithm = FloydWarshallAlgorithm(self.graph_manager)
        result = algorithm.execute()
        
        assert result.success is True
        assert result.path == ["A", "B", "C"]
        assert result.total_cost == 3.0  # 1 + 2
        
    def test_negative_cycle_detection(self):
        """Test Floyd-Warshall negative cycle detection."""
        self.graph_manager.add_node("A")
        self.graph_manager.add_node("B")
        self.graph_manager.add_node("C")
        self.graph_manager.add_edge("A", "B", weight=1)
        self.graph_manager.add_edge("B", "C", weight=1)
        self.graph_manager.add_edge("C", "A", weight=-3)  # Negative cycle
        self.graph_manager.set_source_target("A", "C")
        
        algorithm = FloydWarshallAlgorithm(self.graph_manager)
        result = algorithm.execute()
        
        assert result.success is False
        assert result.negative_cycle_detected is True


class TestAlgorithmCommon:
    """Common test cases for all algorithms."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.graph_manager = GraphManager(directed=True)
        
    def test_no_source_target(self):
        """Test algorithms without source and target set."""
        self.graph_manager.add_node("A")
        self.graph_manager.add_node("B")
        self.graph_manager.add_edge("A", "B", weight=1)
        
        algorithms = [
            BFSAlgorithm(self.graph_manager),
            DFSAlgorithm(self.graph_manager),
            DijkstraAlgorithm(self.graph_manager),
            AStarAlgorithm(self.graph_manager),
            BellmanFordAlgorithm(self.graph_manager),
            FloydWarshallAlgorithm(self.graph_manager)
        ]
        
        for algorithm in algorithms:
            result = algorithm.execute()
            assert result.success is False
            assert "source and target" in result.error_message.lower()
            
    def test_empty_graph(self):
        """Test algorithms on empty graph."""
        self.graph_manager.set_source_target("A", "B")
        
        algorithms = [
            BFSAlgorithm(self.graph_manager),
            DFSAlgorithm(self.graph_manager),
            DijkstraAlgorithm(self.graph_manager),
            AStarAlgorithm(self.graph_manager),
            BellmanFordAlgorithm(self.graph_manager),
            FloydWarshallAlgorithm(self.graph_manager)
        ]
        
        for algorithm in algorithms:
            result = algorithm.execute()
            assert result.success is False
            
    def test_single_node(self):
        """Test algorithms with single node."""
        self.graph_manager.add_node("A")
        self.graph_manager.set_source_target("A", "A")
        
        algorithms = [
            BFSAlgorithm(self.graph_manager),
            DFSAlgorithm(self.graph_manager),
            DijkstraAlgorithm(self.graph_manager),
            AStarAlgorithm(self.graph_manager),
            BellmanFordAlgorithm(self.graph_manager),
            FloydWarshallAlgorithm(self.graph_manager)
        ]
        
        for algorithm in algorithms:
            result = algorithm.execute()
            assert result.success is True
            assert result.path == ["A"]
            assert result.total_cost == 0.0
