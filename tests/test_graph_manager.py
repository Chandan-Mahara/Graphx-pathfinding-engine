"""
Unit tests for GraphManager class.

Tests graph creation, manipulation, validation, and export/import functionality.
"""

import pytest
import tempfile
import os
from src.graph.graph_manager import GraphManager


class TestGraphManager:
    """Test cases for GraphManager class."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.graph_manager = GraphManager(directed=True)
        
    def test_initialization(self):
        """Test GraphManager initialization."""
        assert self.graph_manager.directed is True
        assert self.graph_manager.graph.number_of_nodes() == 0
        assert self.graph_manager.graph.number_of_edges() == 0
        assert self.graph_manager.source_node is None
        assert self.graph_manager.target_node is None
        
    def test_add_node(self):
        """Test adding nodes to the graph."""
        self.graph_manager.add_node("A")
        self.graph_manager.add_node("B", color="red")
        
        assert "A" in self.graph_manager.graph
        assert "B" in self.graph_manager.graph
        assert self.graph_manager.graph.nodes["B"]["color"] == "red"
        
    def test_add_edge(self):
        """Test adding edges to the graph."""
        self.graph_manager.add_node("A")
        self.graph_manager.add_node("B")
        self.graph_manager.add_edge("A", "B", weight=5.0)
        
        assert self.graph_manager.graph.has_edge("A", "B")
        assert self.graph_manager.graph["A"]["B"]["weight"] == 5.0
        
    def test_remove_node(self):
        """Test removing nodes from the graph."""
        self.graph_manager.add_node("A")
        self.graph_manager.add_node("B")
        self.graph_manager.add_edge("A", "B")
        
        self.graph_manager.remove_node("A")
        
        assert "A" not in self.graph_manager.graph
        assert not self.graph_manager.graph.has_edge("A", "B")
        
    def test_remove_edge(self):
        """Test removing edges from the graph."""
        self.graph_manager.add_node("A")
        self.graph_manager.add_node("B")
        self.graph_manager.add_edge("A", "B")
        
        self.graph_manager.remove_edge("A", "B")
        
        assert not self.graph_manager.graph.has_edge("A", "B")
        
    def test_set_source_target(self):
        """Test setting source and target nodes."""
        self.graph_manager.add_node("A")
        self.graph_manager.add_node("B")
        
        self.graph_manager.set_source_target("A", "B")
        
        assert self.graph_manager.source_node == "A"
        assert self.graph_manager.target_node == "B"
        
    def test_set_source_target_invalid(self):
        """Test setting invalid source and target nodes."""
        with pytest.raises(ValueError):
            self.graph_manager.set_source_target("A", "B")
            
    def test_get_neighbors(self):
        """Test getting neighbors of a node."""
        self.graph_manager.add_node("A")
        self.graph_manager.add_node("B")
        self.graph_manager.add_node("C")
        self.graph_manager.add_edge("A", "B")
        self.graph_manager.add_edge("A", "C")
        
        neighbors = self.graph_manager.get_neighbors("A")
        
        assert "B" in neighbors
        assert "C" in neighbors
        assert len(neighbors) == 2
        
    def test_get_edge_weight(self):
        """Test getting edge weight."""
        self.graph_manager.add_node("A")
        self.graph_manager.add_node("B")
        self.graph_manager.add_edge("A", "B", weight=3.5)
        
        weight = self.graph_manager.get_edge_weight("A", "B")
        
        assert weight == 3.5
        
    def test_get_edge_weight_nonexistent(self):
        """Test getting weight of nonexistent edge."""
        weight = self.graph_manager.get_edge_weight("A", "B")
        
        assert weight is None
        
    def test_set_get_node_position(self):
        """Test setting and getting node positions."""
        self.graph_manager.add_node("A")
        self.graph_manager.set_node_position("A", 10.5, 20.3)
        
        pos = self.graph_manager.get_node_position("A")
        
        assert pos == (10.5, 20.3)
        
    def test_is_connected(self):
        """Test graph connectivity."""
        # Disconnected graph
        self.graph_manager.add_node("A")
        self.graph_manager.add_node("B")
        assert not self.graph_manager.is_connected()
        
        # Connected graph
        self.graph_manager.add_edge("A", "B")
        assert self.graph_manager.is_connected()
        
    def test_has_negative_weights(self):
        """Test negative weight detection."""
        self.graph_manager.add_node("A")
        self.graph_manager.add_node("B")
        
        # No negative weights
        self.graph_manager.add_edge("A", "B", weight=1.0)
        assert not self.graph_manager.has_negative_weights()
        
        # Has negative weights
        self.graph_manager.add_edge("B", "A", weight=-1.0)
        assert self.graph_manager.has_negative_weights()
        
    def test_get_graph_info(self):
        """Test getting graph information."""
        self.graph_manager.add_node("A")
        self.graph_manager.add_node("B")
        self.graph_manager.add_edge("A", "B", weight=2.0)
        self.graph_manager.set_source_target("A", "B")
        
        info = self.graph_manager.get_graph_info()
        
        assert info['num_nodes'] == 2
        assert info['num_edges'] == 1
        assert info['is_directed'] is True
        assert info['source_node'] == "A"
        assert info['target_node'] == "B"
        
    def test_export_import_json(self):
        """Test JSON export and import."""
        # Create test graph
        self.graph_manager.add_node("A")
        self.graph_manager.add_node("B")
        self.graph_manager.add_edge("A", "B", weight=3.0)
        self.graph_manager.set_node_position("A", 1.0, 2.0)
        self.graph_manager.set_source_target("A", "B")
        
        # Export to temporary file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            self.graph_manager.export_to_json(f.name)
            temp_file = f.name
            
        try:
            # Create new graph manager and import
            new_graph_manager = GraphManager()
            new_graph_manager.import_from_json(temp_file)
            
            # Verify import
            assert new_graph_manager.directed is True
            assert "A" in new_graph_manager.graph
            assert "B" in new_graph_manager.graph
            assert new_graph_manager.graph.has_edge("A", "B")
            assert new_graph_manager.graph["A"]["B"]["weight"] == 3.0
            assert new_graph_manager.get_node_position("A") == (1.0, 2.0)
            assert new_graph_manager.source_node == "A"
            assert new_graph_manager.target_node == "B"
            
        finally:
            # Clean up
            os.unlink(temp_file)
            
    def test_export_import_csv(self):
        """Test CSV export and import."""
        # Create test graph
        self.graph_manager.add_node("A")
        self.graph_manager.add_node("B")
        self.graph_manager.add_edge("A", "B", weight=4.0)
        self.graph_manager.set_node_position("A", 5.0, 6.0)
        self.graph_manager.set_node_position("B", 7.0, 8.0)
        self.graph_manager.set_source_target("A", "B")
        
        # Export to temporary files
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            nodes_file = f.name
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            edges_file = f.name
            
        try:
            self.graph_manager.export_to_csv(nodes_file, edges_file)
            
            # Create new graph manager and import
            new_graph_manager = GraphManager()
            new_graph_manager.import_from_csv(nodes_file, edges_file)
            
            # Verify import
            assert "A" in new_graph_manager.graph
            assert "B" in new_graph_manager.graph
            assert new_graph_manager.graph.has_edge("A", "B")
            assert new_graph_manager.graph["A"]["B"]["weight"] == 4.0
            assert new_graph_manager.get_node_position("A") == (5.0, 6.0)
            assert new_graph_manager.get_node_position("B") == (7.0, 8.0)
            assert new_graph_manager.source_node == "A"
            assert new_graph_manager.target_node == "B"
            
        finally:
            # Clean up
            os.unlink(nodes_file)
            os.unlink(edges_file)
            
    def test_clear(self):
        """Test clearing the graph."""
        self.graph_manager.add_node("A")
        self.graph_manager.add_node("B")
        self.graph_manager.add_edge("A", "B")
        self.graph_manager.set_node_position("A", 1.0, 2.0)
        self.graph_manager.set_source_target("A", "B")
        
        self.graph_manager.clear()
        
        assert self.graph_manager.graph.number_of_nodes() == 0
        assert self.graph_manager.graph.number_of_edges() == 0
        assert len(self.graph_manager.node_positions) == 0
        assert self.graph_manager.source_node is None
        assert self.graph_manager.target_node is None
