# Examples and Use Cases

## Basic Examples

### Example 1: Simple Path Finding

```python
from src.graph import GraphManager
from src.algorithms import DijkstraAlgorithm

# Create a simple graph
graph_manager = GraphManager(directed=True)

# Add nodes
graph_manager.add_node("A")
graph_manager.add_node("B")
graph_manager.add_node("C")
graph_manager.add_node("D")

# Add edges with weights
graph_manager.add_edge("A", "B", weight=1.0)
graph_manager.add_edge("B", "C", weight=2.0)
graph_manager.add_edge("C", "D", weight=1.5)
graph_manager.add_edge("A", "C", weight=4.0)  # Alternative path

# Set source and target
graph_manager.set_source_target("A", "D")

# Run Dijkstra's algorithm
algorithm = DijkstraAlgorithm(graph_manager)
result = algorithm.execute()

print(f"Path found: {result.path}")
print(f"Total cost: {result.total_cost}")
print(f"Execution time: {result.execution_time:.3f}s")
```

**Expected Output:**
```
Path found: ['A', 'B', 'C', 'D']
Total cost: 4.5
Execution time: 0.001s
```

### Example 2: Algorithm Comparison

```python
from src.graph import GraphManager, GraphGenerator
from src.algorithms import BFSAlgorithm, DijkstraAlgorithm, AStarAlgorithm
from src.metrics import AlgorithmComparator

# Generate a test graph
generator = GraphGenerator()
graph_manager = generator.generate_random_graph(
    num_nodes=20, 
    num_edges=30, 
    weight_range=(1.0, 10.0)
)

# Run multiple algorithms
algorithms = [
    BFSAlgorithm(graph_manager),
    DijkstraAlgorithm(graph_manager),
    AStarAlgorithm(graph_manager)
]

results = []
for algorithm in algorithms:
    result = algorithm.execute()
    results.append({
        'algorithm_name': result.algorithm_name,
        'execution_time': result.execution_time,
        'nodes_visited': result.nodes_visited,
        'total_cost': result.total_cost,
        'success': result.success
    })

# Compare algorithms
comparator = AlgorithmComparator()
graph_info = graph_manager.get_graph_info()
comparison = comparator.compare_algorithms(results, graph_info)

print(f"Best overall: {comparison.best_overall}")
print(f"Fastest: {comparison.fastest}")
print(f"Most accurate: {comparison.most_accurate}")
```

### Example 3: Performance Tracking

```python
from src.graph import GraphManager
from src.algorithms import DijkstraAlgorithm
from src.metrics import PerformanceTracker

# Create graph
graph_manager = GraphManager()
graph_manager.add_node("A")
graph_manager.add_node("B")
graph_manager.add_node("C")
graph_manager.add_edge("A", "B", weight=1.0)
graph_manager.add_edge("B", "C", weight=2.0)
graph_manager.set_source_target("A", "C")

# Set up performance tracking
tracker = PerformanceTracker()
tracker.start_tracking("Dijkstra", graph_manager)

# Run algorithm
algorithm = DijkstraAlgorithm(graph_manager)
result = algorithm.execute()

# Finish tracking
profile = tracker.finish_tracking(result)

# Analyze performance
print(f"Execution time: {profile.total_execution_time:.3f}s")
print(f"Peak memory usage: {profile.peak_memory_usage} bytes")
print(f"Nodes visited: {profile.total_nodes_visited}")
print(f"Efficiency ratio: {profile.path_length / profile.total_nodes_visited:.3f}")
```

## Advanced Examples

### Example 4: Custom Heuristic for A*

```python
import math
from src.graph import GraphManager
from src.algorithms import AStarAlgorithm

def euclidean_heuristic(node1, node2):
    """Custom Euclidean distance heuristic."""
    # Get positions (assuming they exist)
    pos1 = graph_manager.get_node_position(node1)
    pos2 = graph_manager.get_node_position(node2)
    
    if pos1 and pos2:
        return math.sqrt((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2)
    else:
        return 1.0  # Fallback

# Create graph with positions
graph_manager = GraphManager()
graph_manager.add_node("A")
graph_manager.add_node("B")
graph_manager.add_node("C")
graph_manager.add_node("D")

# Set positions for heuristic
graph_manager.set_node_position("A", 0, 0)
graph_manager.set_node_position("B", 1, 0)
graph_manager.set_node_position("C", 1, 1)
graph_manager.set_node_position("D", 0, 1)

# Add edges
graph_manager.add_edge("A", "B", weight=1.0)
graph_manager.add_edge("B", "C", weight=1.0)
graph_manager.add_edge("C", "D", weight=1.0)
graph_manager.add_edge("A", "D", weight=3.0)  # Longer direct path

graph_manager.set_source_target("A", "D")

# Run A* with custom heuristic
algorithm = AStarAlgorithm(graph_manager, euclidean_heuristic)
result = algorithm.execute()

print(f"A* path: {result.path}")
print(f"Cost: {result.total_cost}")
```

### Example 5: Negative Weight Handling

```python
from src.graph import GraphManager
from src.algorithms import BellmanFordAlgorithm

# Create graph with negative weights
graph_manager = GraphManager(directed=True)
graph_manager.add_node("A")
graph_manager.add_node("B")
graph_manager.add_node("C")
graph_manager.add_node("D")

# Add edges including negative weights
graph_manager.add_edge("A", "B", weight=1.0)
graph_manager.add_edge("B", "C", weight=-2.0)  # Negative weight
graph_manager.add_edge("A", "C", weight=4.0)
graph_manager.add_edge("C", "D", weight=1.0)

graph_manager.set_source_target("A", "D")

# Run Bellman-Ford algorithm
algorithm = BellmanFordAlgorithm(graph_manager)
result = algorithm.execute()

if result.success:
    print(f"Path: {result.path}")
    print(f"Cost: {result.total_cost}")
else:
    print(f"Algorithm failed: {result.error_message}")
    if result.negative_cycle_detected:
        print("Negative cycle detected!")
```

### Example 6: Graph Import/Export

```python
import json
from src.graph import GraphManager

# Create and populate graph
graph_manager = GraphManager()
graph_manager.add_node("A")
graph_manager.add_node("B")
graph_manager.add_node("C")
graph_manager.add_edge("A", "B", weight=1.0)
graph_manager.add_edge("B", "C", weight=2.0)
graph_manager.set_node_position("A", 0, 0)
graph_manager.set_node_position("B", 1, 0)
graph_manager.set_node_position("C", 2, 0)
graph_manager.set_source_target("A", "C")

# Export to JSON
graph_manager.export_to_json("my_graph.json")

# Create new graph manager and import
new_graph_manager = GraphManager()
new_graph_manager.import_from_json("my_graph.json")

# Verify import
print(f"Nodes: {new_graph_manager.get_nodes()}")
print(f"Edges: {new_graph_manager.get_edges()}")
print(f"Source: {new_graph_manager.source_node}")
print(f"Target: {new_graph_manager.target_node}")
```

## Real-World Use Cases

### Use Case 1: GPS Navigation System

```python
from src.graph import GraphManager, GraphGenerator
from src.algorithms import AStarAlgorithm
from src.visualization import GraphVisualizer

def create_road_network():
    """Create a simplified road network."""
    generator = GraphGenerator()
    return generator.generate_road_network_graph(
        num_intersections=50,
        avg_connections=3,
        weight_range=(0.1, 5.0)  # Distance in kilometers
    )

def navigation_heuristic(node1, node2):
    """Heuristic based on straight-line distance."""
    pos1 = graph_manager.get_node_position(node1)
    pos2 = graph_manager.get_node_position(node2)
    
    if pos1 and pos2:
        # Convert to kilometers (assuming positions are in meters)
        return math.sqrt((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2) / 1000
    return 1.0

# Create road network
graph_manager = create_road_network()

# Set start and destination
graph_manager.set_source_target("intersection_0", "intersection_49")

# Find optimal route
algorithm = AStarAlgorithm(graph_manager, navigation_heuristic)
result = algorithm.execute()

if result.success:
    print(f"Route found: {len(result.path)} intersections")
    print(f"Total distance: {result.total_cost:.2f} km")
    print(f"Route: {' -> '.join(result.path)}")
    
    # Visualize route
    visualizer = GraphVisualizer()
    fig = visualizer.create_graph_visualization(
        graph_manager,
        highlight_path=result.path,
        show_weights=True
    )
    fig.show()
```

### Use Case 2: Network Packet Routing

```python
from src.graph import GraphManager
from src.algorithms import DijkstraAlgorithm, FloydWarshallAlgorithm

def create_network_topology():
    """Create a network topology with routers and links."""
    graph_manager = GraphManager(directed=False)  # Bidirectional links
    
    # Add routers
    routers = ["router_1", "router_2", "router_3", "router_4", "router_5"]
    for router in routers:
        graph_manager.add_node(router)
    
    # Add network links with latency weights
    links = [
        ("router_1", "router_2", 10),  # 10ms latency
        ("router_2", "router_3", 15),
        ("router_3", "router_4", 8),
        ("router_4", "router_5", 12),
        ("router_1", "router_3", 25),  # Longer path
        ("router_2", "router_4", 20)
    ]
    
    for source, target, latency in links:
        graph_manager.add_edge(source, target, weight=latency)
    
    return graph_manager

# Create network
graph_manager = create_network_topology()

# Find shortest path between two routers
graph_manager.set_source_target("router_1", "router_5")
algorithm = DijkstraAlgorithm(graph_manager)
result = algorithm.execute()

print(f"Optimal route: {' -> '.join(result.path)}")
print(f"Total latency: {result.total_cost}ms")

# For all-pairs shortest paths (network analysis)
all_pairs_algorithm = FloydWarshallAlgorithm(graph_manager)
all_pairs_result = all_pairs_algorithm.execute()

if all_pairs_result.success:
    print("All-pairs shortest paths computed successfully")
```

### Use Case 3: Game AI Pathfinding

```python
from src.graph import GraphManager, GraphGenerator
from src.algorithms import AStarAlgorithm

def create_game_map():
    """Create a game map with obstacles and terrain."""
    generator = GraphGenerator()
    return generator.generate_grid_graph(
        rows=10,
        cols=10,
        weight_range=(1.0, 5.0),  # Different terrain costs
        diagonal_edges=True
    )

def game_heuristic(node1, node2):
    """Manhattan distance heuristic for grid-based games."""
    # Parse grid coordinates
    x1, y1 = map(int, node1.strip("()").split(","))
    x2, y2 = map(int, node2.strip("()").split(","))
    
    return abs(x1 - x2) + abs(y1 - y2)

# Create game map
graph_manager = create_game_map()

# Set player and target positions
graph_manager.set_source_target("(0,0)", "(9,9)")

# Find path for AI character
algorithm = AStarAlgorithm(graph_manager, game_heuristic)
result = algorithm.execute()

if result.success:
    print(f"AI path found: {len(result.path)} steps")
    print(f"Path cost: {result.total_cost}")
    
    # Convert to game coordinates
    game_path = []
    for node in result.path:
        x, y = map(int, node.strip("()").split(","))
        game_path.append((x, y))
    
    print(f"Game coordinates: {game_path}")
```

### Use Case 4: Supply Chain Optimization

```python
from src.graph import GraphManager
from src.algorithms import BellmanFordAlgorithm
from src.metrics import PerformanceTracker, MetricsAnalyzer

def create_supply_chain():
    """Create a supply chain network with costs and capacities."""
    graph_manager = GraphManager(directed=True)
    
    # Add facilities
    facilities = [
        "supplier_A", "supplier_B", "warehouse_1", "warehouse_2",
        "factory_1", "factory_2", "retailer_1", "retailer_2"
    ]
    
    for facility in facilities:
        graph_manager.add_node(facility)
    
    # Add supply chain links with costs (including negative costs for discounts)
    links = [
        ("supplier_A", "warehouse_1", 100),
        ("supplier_B", "warehouse_1", 120),
        ("supplier_A", "warehouse_2", 150),
        ("warehouse_1", "factory_1", 50),
        ("warehouse_1", "factory_2", 60),
        ("warehouse_2", "factory_1", 80),
        ("factory_1", "retailer_1", 30),
        ("factory_1", "retailer_2", 40),
        ("factory_2", "retailer_1", 35),
        ("factory_2", "retailer_2", 45),
        # Bulk discount routes (negative costs)
        ("supplier_A", "factory_1", -10),  # Direct bulk route
        ("warehouse_1", "retailer_1", -5)   # Direct warehouse to retail
    ]
    
    for source, target, cost in links:
        graph_manager.add_edge(source, target, weight=cost)
    
    return graph_manager

# Create supply chain
graph_manager = create_supply_chain()

# Find optimal supply route
graph_manager.set_source_target("supplier_A", "retailer_2")

# Use Bellman-Ford for negative costs
algorithm = BellmanFordAlgorithm(graph_manager)
result = algorithm.execute()

if result.success:
    print(f"Optimal supply route: {' -> '.join(result.path)}")
    print(f"Total cost: {result.total_cost}")
    
    # Analyze performance
    tracker = PerformanceTracker()
    tracker.start_tracking("Bellman-Ford", graph_manager)
    profile = tracker.finish_tracking(result)
    
    efficiency = tracker.calculate_efficiency_metrics(profile)
    print(f"Route efficiency: {efficiency['path_efficiency']:.3f}")
    print(f"Cost efficiency: {efficiency['cost_efficiency']:.3f}")
else:
    print(f"Route optimization failed: {result.error_message}")
```

## Performance Benchmarking

### Example 7: Algorithm Performance Comparison

```python
import time
from src.graph import GraphManager, GraphGenerator
from src.algorithms import *
from src.metrics import PerformanceTracker, AlgorithmComparator

def benchmark_algorithms():
    """Benchmark all algorithms on different graph sizes."""
    graph_sizes = [10, 20, 50, 100]
    results = []
    
    for size in graph_sizes:
        print(f"Testing with {size} nodes...")
        
        # Generate test graph
        generator = GraphGenerator()
        graph_manager = generator.generate_random_graph(
            num_nodes=size,
            num_edges=size * 2,
            weight_range=(1.0, 10.0)
        )
        
        # Test all algorithms
        algorithms = [
            BFSAlgorithm(graph_manager),
            DFSAlgorithm(graph_manager),
            DijkstraAlgorithm(graph_manager),
            AStarAlgorithm(graph_manager),
            BellmanFordAlgorithm(graph_manager),
            FloydWarshallAlgorithm(graph_manager)
        ]
        
        for algorithm in algorithms:
            tracker = PerformanceTracker()
            tracker.start_tracking(algorithm.name, graph_manager)
            
            result = algorithm.execute()
            profile = tracker.finish_tracking(result)
            
            results.append({
                'graph_size': size,
                'algorithm': algorithm.name,
                'execution_time': result.execution_time,
                'nodes_visited': result.nodes_visited,
                'memory_usage': result.memory_usage,
                'success': result.success
            })
    
    return results

# Run benchmark
benchmark_results = benchmark_algorithms()

# Analyze results
analyzer = MetricsAnalyzer()
report = analyzer.generate_performance_report(benchmark_results)

print("Performance Analysis Report:")
print(f"Total tests: {report['summary']['total_data_points']}")
print(f"Algorithms tested: {report['summary']['algorithms_tested']}")

# Show recommendations
for recommendation in report['recommendations']:
    print(f"- {recommendation}")
```

## Integration Examples

### Example 8: Streamlit Integration

```python
import streamlit as st
from src.graph import GraphManager, GraphGenerator
from src.algorithms import DijkstraAlgorithm
from src.visualization import GraphVisualizer

def main():
    st.title("Path Optimization Demo")
    
    # Graph creation
    if st.button("Generate Random Graph"):
        generator = GraphGenerator()
        graph_manager = generator.generate_random_graph(10, 15)
        st.session_state.graph_manager = graph_manager
    
    if 'graph_manager' in st.session_state:
        # Algorithm selection
        algorithm_name = st.selectbox("Select Algorithm", ["Dijkstra", "A*", "BFS"])
        
        if st.button("Run Algorithm"):
            if algorithm_name == "Dijkstra":
                algorithm = DijkstraAlgorithm(st.session_state.graph_manager)
            
            result = algorithm.execute()
            
            # Display results
            st.write(f"Path: {result.path}")
            st.write(f"Cost: {result.total_cost}")
            st.write(f"Time: {result.execution_time:.3f}s")
            
            # Visualize
            visualizer = GraphVisualizer()
            fig = visualizer.create_graph_visualization(
                st.session_state.graph_manager,
                highlight_path=result.path
            )
            st.plotly_chart(fig)

if __name__ == "__main__":
    main()
```

### Example 9: Batch Processing

```python
import json
from src.graph import GraphManager
from src.algorithms import DijkstraAlgorithm
from src.metrics import PerformanceTracker

def process_graph_batch(graph_files):
    """Process multiple graphs in batch."""
    results = []
    
    for graph_file in graph_files:
        # Load graph
        graph_manager = GraphManager()
        graph_manager.import_from_json(graph_file)
        
        # Run algorithm
        algorithm = DijkstraAlgorithm(graph_manager)
        result = algorithm.execute()
        
        # Track performance
        tracker = PerformanceTracker()
        tracker.start_tracking("Dijkstra", graph_manager)
        profile = tracker.finish_tracking(result)
        
        # Store results
        results.append({
            'graph_file': graph_file,
            'result': result,
            'performance': profile
        })
    
    return results

# Process multiple graphs
graph_files = ["graph1.json", "graph2.json", "graph3.json"]
batch_results = process_graph_batch(graph_files)

# Export batch results
with open("batch_results.json", "w") as f:
    json.dump(batch_results, f, indent=2, default=str)
```

These examples demonstrate the versatility and power of the Professional Path Optimization system across various domains and use cases.
