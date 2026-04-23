# API Reference

## Graph Management

### GraphManager

The main class for managing graph data structures and operations.

#### Methods

##### `__init__(directed: bool = True)`
Initialize the graph manager.
- **Parameters:**
  - `directed` (bool): Whether the graph is directed (default: True)

##### `add_node(node: str, **attributes) -> None`
Add a node to the graph.
- **Parameters:**
  - `node` (str): Node identifier
  - `**attributes`: Additional node attributes

##### `add_edge(u: str, v: str, weight: float = 1.0, **attributes) -> None`
Add an edge to the graph.
- **Parameters:**
  - `u` (str): Source node
  - `v` (str): Target node
  - `weight` (float): Edge weight (default: 1.0)
  - `**attributes`: Additional edge attributes

##### `remove_node(node: str) -> None`
Remove a node and all its edges.

##### `remove_edge(u: str, v: str) -> None`
Remove an edge from the graph.

##### `get_nodes() -> List[str]`
Get list of all nodes.

##### `get_edges() -> List[Tuple[str, str, Dict]]`
Get list of all edges with attributes.

##### `get_neighbors(node: str) -> List[str]`
Get neighbors of a node.

##### `get_edge_weight(u: str, v: str) -> Optional[float]`
Get weight of an edge.

##### `set_node_position(node: str, x: float, y: float) -> None`
Set position for a node (for visualization).

##### `get_node_position(node: str) -> Optional[Tuple[float, float]]`
Get position of a node.

##### `set_source_target(source: str, target: str) -> None`
Set source and target nodes for pathfinding.

##### `get_source_target() -> Tuple[Optional[str], Optional[str]]`
Get source and target nodes.

##### `is_connected() -> bool`
Check if the graph is connected.

##### `has_negative_weights() -> bool`
Check if graph has negative edge weights.

##### `get_graph_info() -> Dict[str, Any]`
Get comprehensive graph information.

##### `export_to_json(filepath: str) -> None`
Export graph to JSON file.

##### `import_from_json(filepath: str) -> None`
Import graph from JSON file.

##### `export_to_csv(nodes_file: str, edges_file: str) -> None`
Export graph to CSV files.

##### `import_from_csv(nodes_file: str, edges_file: str) -> None`
Import graph from CSV files.

##### `clear() -> None`
Clear the entire graph.

### GraphValidator

Validates graph properties and ensures compatibility with algorithms.

#### Methods

##### `validate_graph_for_algorithm(graph_manager, algorithm: str) -> Tuple[bool, List[str]]`
Validate graph for specific algorithm requirements.
- **Parameters:**
  - `graph_manager`: GraphManager instance
  - `algorithm`: Algorithm name
- **Returns:**
  - Tuple of (is_valid, list_of_errors)

##### `validate_edge_weights(graph_manager) -> Tuple[bool, List[str]]`
Validate edge weights in the graph.

##### `validate_node_names(graph_manager) -> Tuple[bool, List[str]]`
Validate node naming conventions.

##### `check_path_exists(graph_manager) -> Tuple[bool, Optional[List[str]]]`
Check if a path exists between source and target.

##### `detect_negative_cycles(graph_manager) -> Tuple[bool, List[List[str]]]`
Detect negative cycles in the graph.

##### `get_graph_statistics(graph_manager) -> Dict[str, any]`
Get comprehensive graph statistics.

##### `suggest_improvements(graph_manager) -> List[str]`
Suggest improvements for the graph.

### GraphGenerator

Generates various types of graphs for testing and demonstration.

#### Methods

##### `generate_random_graph(num_nodes: int, num_edges: int, weight_range: Tuple[float, float] = (1.0, 10.0), directed: bool = True, connected: bool = True) -> GraphManager`
Generate a random graph with specified parameters.

##### `generate_grid_graph(rows: int, cols: int, weight_range: Tuple[float, float] = (1.0, 10.0), diagonal_edges: bool = False) -> GraphManager`
Generate a grid graph.

##### `generate_complete_graph(num_nodes: int, weight_range: Tuple[float, float] = (1.0, 10.0), directed: bool = False) -> GraphManager`
Generate a complete graph.

##### `generate_tree_graph(num_nodes: int, branching_factor: int = 2, weight_range: Tuple[float, float] = (1.0, 10.0)) -> GraphManager`
Generate a tree graph.

##### `generate_scale_free_graph(num_nodes: int, num_edges: int, weight_range: Tuple[float, float] = (1.0, 10.0)) -> GraphManager`
Generate a scale-free graph.

##### `generate_road_network_graph(num_intersections: int, avg_connections: int = 3, weight_range: Tuple[float, float] = (1.0, 20.0)) -> GraphManager`
Generate a road network-like graph.

## Algorithms

### BaseAlgorithm

Abstract base class for all pathfinding algorithms.

#### Properties

##### `name: str`
Get the name of the algorithm.

##### `time_complexity: str`
Get the time complexity of the algorithm.

##### `space_complexity: str`
Get the space complexity of the algorithm.

#### Methods

##### `execute(step_by_step: bool = False) -> AlgorithmResult`
Execute the algorithm with optional step-by-step mode.

##### `get_algorithm_info() -> Dict[str, Any]`
Get information about the algorithm.

### BFSAlgorithm

Breadth-First Search algorithm for unweighted shortest path finding.

### DFSAlgorithm

Depth-First Search algorithm for path exploration.

### DijkstraAlgorithm

Dijkstra's algorithm for single-source shortest path finding.

### AStarAlgorithm

A* algorithm for heuristic-based shortest path finding.

#### Methods

##### `__init__(graph_manager, heuristic_func: Optional[Callable[[str, str], float]] = None)`
Initialize A* algorithm with optional custom heuristic function.

### BellmanFordAlgorithm

Bellman-Ford algorithm for single-source shortest path finding with negative weight support.

### FloydWarshallAlgorithm

Floyd-Warshall algorithm for all-pairs shortest path finding.

## Visualization

### GraphVisualizer

Interactive graph visualization using Plotly.

#### Methods

##### `create_graph_visualization(graph_manager, highlight_path: Optional[List[str]] = None, highlight_nodes: Optional[List[str]] = None, highlight_edges: Optional[List[Tuple[str, str]]] = None, show_weights: bool = True, show_labels: bool = True, layout_type: str = "spring") -> go.Figure`
Create an interactive graph visualization.

##### `create_algorithm_comparison_chart(results: List[Dict[str, Any]]) -> go.Figure`
Create a comparison chart for multiple algorithm results.

##### `create_performance_metrics_chart(metrics: Dict[str, List[float]]) -> go.Figure`
Create a performance metrics chart.

### AlgorithmVisualizer

Visualizes algorithm execution steps and internal operations.

#### Methods

##### `create_step_visualization(step, graph_manager) -> go.Figure`
Create visualization for a single algorithm step.

##### `create_execution_timeline(steps: List[Any]) -> go.Figure`
Create execution timeline visualization.

##### `create_queue_evolution_chart(steps: List[Any]) -> go.Figure`
Create queue evolution visualization.

##### `create_distance_evolution_chart(steps: List[Any]) -> go.Figure`
Create distance evolution visualization.

### PerformanceVisualizer

Visualizes performance metrics and algorithm comparisons.

#### Methods

##### `create_algorithm_comparison_chart(results: List[Dict[str, Any]]) -> go.Figure`
Create comprehensive algorithm comparison chart.

##### `create_performance_over_time_chart(metrics_history: List[Dict[str, Any]]) -> go.Figure`
Create performance metrics over time chart.

##### `create_efficiency_analysis_chart(results: List[Dict[str, Any]]) -> go.Figure`
Create efficiency analysis chart.

##### `create_statistical_summary_chart(results: List[Dict[str, Any]]) -> go.Figure`
Create statistical summary chart.

##### `create_heatmap_comparison(comparison_matrix: Dict[str, Dict[str, float]]) -> go.Figure`
Create heatmap comparison of algorithms.

##### `create_performance_distribution_chart(results: List[Dict[str, Any]]) -> go.Figure`
Create performance distribution chart.

##### `create_memory_usage_chart(results: List[Dict[str, Any]]) -> go.Figure`
Create memory usage analysis chart.

## Performance Metrics

### PerformanceTracker

Tracks and analyzes performance metrics for algorithm execution.

#### Methods

##### `start_tracking(algorithm_name: str, graph_manager) -> None`
Start tracking performance for an algorithm execution.

##### `take_snapshot(step_number: int, nodes_visited: int, edges_explored: int, queue_size: int = 0) -> None`
Take a performance snapshot at the current moment.

##### `finish_tracking(algorithm_result) -> AlgorithmPerformanceProfile`
Finish tracking and return the complete performance profile.

##### `get_current_metrics() -> Optional[Dict[str, Any]]`
Get current performance metrics without taking a snapshot.

##### `calculate_efficiency_metrics(profile: AlgorithmPerformanceProfile) -> Dict[str, float]`
Calculate efficiency metrics for a performance profile.

##### `compare_profiles(profiles: List[AlgorithmPerformanceProfile]) -> Dict[str, Any]`
Compare multiple performance profiles.

##### `export_profile(profile: AlgorithmPerformanceProfile, filepath: str) -> None`
Export performance profile to file.

##### `import_profile(filepath: str) -> AlgorithmPerformanceProfile`
Import performance profile from file.

### AlgorithmComparator

Compares and analyzes different pathfinding algorithms.

#### Methods

##### `compare_algorithms(results: List[Dict[str, Any]], graph_info: Dict[str, Any]) -> ComparisonSummary`
Compare multiple algorithm results.

##### `get_algorithm_recommendations(graph_info: Dict[str, Any]) -> List[str]`
Get algorithm recommendations based on graph characteristics.

##### `export_comparison(summary: ComparisonSummary, filepath: str) -> None`
Export comparison results to file.

##### `get_comparison_history() -> List[ComparisonSummary]`
Get history of all comparisons performed.

### MetricsAnalyzer

Advanced statistical analysis of algorithm performance metrics.

#### Methods

##### `analyze_metric_distribution(values: List[float]) -> StatisticalAnalysis`
Perform statistical analysis on a metric distribution.

##### `analyze_trend(values: List[float], timestamps: Optional[List[float]] = None) -> TrendAnalysis`
Analyze trend in a time series of values.

##### `predict_performance(historical_data: List[Dict[str, Any]], graph_size: int) -> PerformancePrediction`
Predict algorithm performance for a given graph size.

##### `analyze_correlations(metrics_data: List[Dict[str, Any]]) -> Dict[str, float]`
Analyze correlations between different metrics.

##### `detect_performance_anomalies(metrics_data: List[Dict[str, Any]]) -> List[Dict[str, Any]]`
Detect performance anomalies in the data.

##### `generate_performance_report(metrics_data: List[Dict[str, Any]]) -> Dict[str, Any]`
Generate comprehensive performance report.

## Data Structures

### AlgorithmResult

Complete result of algorithm execution.

#### Properties

- `algorithm_name: str`
- `path: Optional[List[str]]`
- `total_cost: Optional[float]`
- `execution_time: float`
- `steps: List[AlgorithmStep]`
- `nodes_visited: int`
- `edges_explored: int`
- `memory_usage: int`
- `success: bool`
- `error_message: Optional[str]`
- `negative_cycle_detected: bool`

### AlgorithmStep

Represents a single step in algorithm execution.

#### Properties

- `step_number: int`
- `step_type: StepType`
- `current_node: Optional[str]`
- `visited_nodes: List[str]`
- `distances: Dict[str, float]`
- `previous_nodes: Dict[str, Optional[str]]`
- `queue_state: List[Tuple[str, float]]`
- `edge_processed: Optional[Tuple[str, str]]`
- `path_found: Optional[List[str]]`
- `message: str`
- `execution_time: float`

### StepType

Enumeration of algorithm step types.

#### Values

- `NODE_SELECTED`
- `EDGE_RELAXED`
- `DISTANCE_UPDATED`
- `QUEUE_UPDATED`
- `PATH_FOUND`
- `ALGORITHM_COMPLETE`
- `NEGATIVE_CYCLE_DETECTED`

### PerformanceSnapshot

Snapshot of performance metrics at a specific point in time.

#### Properties

- `timestamp: float`
- `execution_time: float`
- `memory_usage: int`
- `cpu_usage: float`
- `nodes_visited: int`
- `edges_explored: int`
- `queue_size: int`
- `step_number: int`

### AlgorithmPerformanceProfile

Complete performance profile for an algorithm execution.

#### Properties

- `algorithm_name: str`
- `graph_size: int`
- `graph_edges: int`
- `graph_density: float`
- `start_time: float`
- `end_time: float`
- `total_execution_time: float`
- `peak_memory_usage: int`
- `average_memory_usage: int`
- `peak_cpu_usage: float`
- `average_cpu_usage: float`
- `total_nodes_visited: int`
- `total_edges_explored: int`
- `path_found: bool`
- `path_length: int`
- `path_cost: Optional[float]`
- `snapshots: List[PerformanceSnapshot]`

## Utility Functions

### Helper Functions

#### `format_time(seconds: float) -> str`
Format time duration in a human-readable format.

#### `format_memory(bytes_value: int) -> str`
Format memory usage in a human-readable format.

#### `calculate_euclidean_distance(pos1: Tuple[float, float], pos2: Tuple[float, float]) -> float`
Calculate Euclidean distance between two points.

#### `calculate_manhattan_distance(pos1: Tuple[float, float], pos2: Tuple[float, float]) -> float`
Calculate Manhattan distance between two points.

#### `validate_node_name(node_name: str) -> bool`
Validate node name format.

#### `validate_edge_weight(weight: float) -> bool`
Validate edge weight value.

#### `generate_node_positions(num_nodes: int, layout_type: str = "circular") -> Dict[str, Tuple[float, float]]`
Generate node positions for visualization.

#### `calculate_graph_density(num_nodes: int, num_edges: int, directed: bool = True) -> float`
Calculate graph density.

#### `find_shortest_path_length(graph_manager, source: str, target: str) -> Optional[int]`
Find the shortest path length between two nodes.

#### `calculate_path_cost(graph_manager, path: List[str]) -> float`
Calculate total cost of a path.

#### `is_path_valid(graph_manager, path: List[str]) -> bool`
Check if a path is valid in the graph.

#### `get_algorithm_info(algorithm_name: str) -> Dict[str, Any]`
Get information about an algorithm.

#### `create_sample_graphs() -> Dict[str, Any]`
Create sample graphs for demonstration.

#### `export_graph_to_networkx(graph_manager) -> Any`
Export GraphManager to NetworkX graph.

#### `import_graph_from_networkx(nx_graph, graph_manager) -> None`
Import NetworkX graph to GraphManager.
