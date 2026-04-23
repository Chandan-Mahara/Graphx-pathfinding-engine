# User Guide

## Getting Started

### Installation

1. **Clone or download the project** to your local machine.

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser** and navigate to the URL shown in the terminal (typically `http://localhost:8501`).

## Interface Overview

The application consists of four main tabs:

1. **📈 Graph Visualization** - View and interact with your graph
2. **🔍 Algorithm Execution** - Run pathfinding algorithms step-by-step
3. **📊 Performance Analysis** - Compare algorithm performance
4. **📋 Results Summary** - View and export results

## Creating Graphs

### Manual Graph Creation

1. **Add Nodes:**
   - Enter a node name in the "Node name" field
   - Click "Add Node" to add it to the graph
   - Node names should be alphanumeric (letters, numbers, underscores, hyphens)

2. **Add Edges:**
   - Select source and target nodes from the dropdowns
   - Set the edge weight (default: 1.0)
   - Click "Add Edge" to connect the nodes

3. **Set Source and Target:**
   - Choose source and target nodes for pathfinding
   - These determine the start and end points for algorithms

### Random Graph Generation

1. **Configure Parameters:**
   - **Number of nodes:** 5-50 nodes
   - **Number of edges:** Must be at least (nodes - 1) for connectivity
   - **Weight range:** Minimum and maximum edge weights
   - **Directed graph:** Whether edges have direction

2. **Generate:** Click "Generate Random Graph"

### Grid Graph Generation

1. **Set Dimensions:**
   - **Rows:** Number of rows (2-20)
   - **Columns:** Number of columns (2-20)
   - **Weight range:** Edge weight range
   - **Diagonal edges:** Include diagonal connections

2. **Generate:** Click "Generate Grid Graph"

### Other Graph Types

- **Complete Graph:** Every node connected to every other node
- **Tree Graph:** Hierarchical structure with branching
- **Import from File:** Load graphs from JSON or CSV files

## Running Algorithms

### Algorithm Selection

Choose from six pathfinding algorithms:

- **BFS (Breadth-First Search):** Best for unweighted graphs
- **DFS (Depth-First Search):** Good for path exploration
- **Dijkstra:** Optimal for weighted graphs with non-negative weights
- **A*:** Efficient with good heuristics
- **Bellman-Ford:** Handles negative weights and detects cycles
- **Floyd-Warshall:** Finds all-pairs shortest paths

### Execution Options

- **Step-by-step execution:** Pause between algorithm steps
- **Auto-play visualization:** Automatically advance through steps
- **Play speed:** Control the speed of step-by-step execution

### Running Algorithms

1. **Select algorithms** from the multiselect dropdown
2. **Configure execution options** (step-by-step, auto-play, speed)
3. **Click "▶️ Run Algorithms"** to start execution
4. **Monitor progress** with the progress bar and status updates

## Understanding Results

### Algorithm Execution Tab

- **Execution metrics:** Time, nodes visited, edges explored
- **Path information:** Found path and total cost
- **Step-by-step visualization:** See how the algorithm progresses
- **Step navigation:** Move through algorithm steps manually

### Performance Analysis Tab

- **Comparison charts:** Visual comparison of algorithm performance
- **Detailed metrics:** Comprehensive performance data
- **Recommendations:** Algorithm suggestions based on your graph

### Results Summary Tab

- **Summary statistics:** Overall performance overview
- **Results table:** Detailed results for each algorithm
- **Export options:** Download results as CSV or JSON

## Graph Visualization

### Visualization Options

- **Show edge weights:** Display weights on edges
- **Show node labels:** Display node names
- **Layout type:** Choose from spring, circular, or hierarchical layouts
- **Highlight path:** Show the path found by a specific algorithm

### Node Colors

- **Green:** Source node
- **Purple:** Target node
- **Red:** Nodes in the found path
- **Light blue:** Regular nodes
- **Orange:** Highlighted nodes

### Edge Colors

- **Red:** Edges in the found path
- **Orange:** Highlighted edges
- **Light gray:** Regular edges

## Performance Analysis

### Understanding Metrics

- **Execution Time:** How long the algorithm took to run
- **Nodes Visited:** Number of nodes explored
- **Edges Explored:** Number of edges examined
- **Memory Usage:** Approximate memory consumption
- **Path Cost:** Total weight of the found path

### Algorithm Comparison

The system automatically compares algorithms and provides:

- **Best Overall:** Algorithm with highest combined score
- **Fastest:** Algorithm with shortest execution time
- **Most Memory Efficient:** Algorithm using least memory
- **Most Accurate:** Algorithm finding the lowest cost path

### Recommendations

Based on your graph characteristics, the system suggests:

- **Suitable algorithms** for your graph type
- **Performance optimizations**
- **Graph improvements**

## Exporting and Importing

### Exporting Results

1. **CSV Export:** Download results as a spreadsheet
2. **JSON Export:** Download complete report with all data
3. **Graph Export:** Save your graph for later use

### Importing Graphs

1. **JSON Format:**
   ```json
   {
     "directed": true,
     "nodes": [["A", {}], ["B", {}]],
     "edges": [["A", "B", {"weight": 1.0}]],
     "node_positions": {"A": [0, 0], "B": [1, 0]},
     "source_node": "A",
     "target_node": "B"
   }
   ```

2. **CSV Format:**
   - **Nodes file:** `node,x,y,is_source,is_target`
   - **Edges file:** `source,target,weight`

## Tips and Best Practices

### Graph Design

- **Start simple:** Begin with small graphs to understand the algorithms
- **Use meaningful names:** Choose descriptive node names
- **Consider weights:** Use realistic edge weights for your use case
- **Test connectivity:** Ensure your graph is connected for pathfinding

### Algorithm Selection

- **Unweighted graphs:** Use BFS for shortest path by number of edges
- **Weighted graphs:** Use Dijkstra for non-negative weights
- **Negative weights:** Use Bellman-Ford
- **Large graphs:** Consider A* with a good heuristic
- **All-pairs:** Use Floyd-Warshall for multiple source-target pairs

### Performance Optimization

- **Graph size:** Larger graphs take longer to process
- **Graph density:** Dense graphs may favor different algorithms
- **Weight distribution:** Consider the range of edge weights
- **Heuristics:** For A*, use domain-specific heuristics when possible

## Troubleshooting

### Common Issues

1. **"No path found":**
   - Check if source and target nodes are connected
   - Verify the graph is not empty
   - Ensure nodes exist in the graph

2. **"Graph validation failed":**
   - Check for isolated nodes
   - Verify edge weights are valid numbers
   - Ensure source and target nodes are set

3. **"Algorithm execution failed":**
   - Check for negative weights (Dijkstra/A* can't handle them)
   - Verify the graph structure is valid
   - Try a different algorithm

4. **Performance issues:**
   - Reduce graph size for testing
   - Use simpler algorithms for large graphs
   - Check system resources

### Error Messages

- **"Source and target nodes must be set":** Set source and target before running algorithms
- **"Graph has no nodes":** Create or import a graph first
- **"Negative weights detected":** Use Bellman-Ford for negative weights
- **"No path found from source to target":** Check graph connectivity

## Advanced Features

### Custom Heuristics (A*)

For A* algorithm, you can provide custom heuristic functions:

```python
def custom_heuristic(node1, node2):
    # Your heuristic calculation
    return distance
```

### Performance Tracking

The system automatically tracks:
- Execution time
- Memory usage
- CPU usage
- Algorithm steps
- Efficiency metrics

### Statistical Analysis

Advanced analysis includes:
- Trend detection
- Anomaly detection
- Performance prediction
- Correlation analysis

## Examples

### Example 1: Simple Path

1. Create nodes: A, B, C, D
2. Add edges: A→B (weight 1), B→C (weight 2), C→D (weight 1)
3. Set source: A, target: D
4. Run Dijkstra algorithm
5. Result: Path A→B→C→D with cost 4

### Example 2: Grid Navigation

1. Generate 5x5 grid graph
2. Set source: (0,0), target: (4,4)
3. Run A* algorithm
4. Compare with Dijkstra for performance

### Example 3: Network Analysis

1. Import real network data
2. Run multiple algorithms
3. Analyze performance differences
4. Export results for further analysis

## Support

For additional help:

1. **Check the API Reference** for detailed function documentation
2. **Review the examples** in the documentation
3. **Run the test suite** to verify installation
4. **Check the console** for error messages and logs

## Keyboard Shortcuts

- **Space:** Play/pause step-by-step execution
- **Left Arrow:** Previous step
- **Right Arrow:** Next step
- **R:** Reset to beginning
- **E:** Export current results
