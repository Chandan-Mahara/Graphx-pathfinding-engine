# 🗺️ Professional Path Optimization - Graph Algorithm Visualizer

An advanced web application for visualizing and comparing graph pathfinding algorithms with real-time performance analysis.

## 🎯 Features

- **6 Pathfinding Algorithms**: BFS, DFS, Dijkstra, A*, Bellman-Ford, Floyd-Warshall
- **Real-time Visualization**: Interactive graph visualization with Plotly
- **Performance Analysis**: Detailed metrics and comparison charts
- **Multiple Input Methods**: Manual input, random generation, file import
- **Step-by-Step Animation**: Watch algorithms execute in real-time
- **Weighted Graphs**: Support for positive and negative edge weights
- **Comprehensive Metrics**: Nodes visited, edges explored, execution time, memory usage

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Git (optional, for cloning repository)

## 🚀 Installation

### Step 1: Clone or Download the Project

```bash
cd "C:\Users\singh\OneDrive\Desktop\PBL_MCA\PBL_Final\Project"
```

### Step 2: Create Virtual Environment (Recommended)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```powershell
pip install -r requirements.txt
```

### Step 4: Run the Application

```powershell
streamlit run app.py
```

The application will open automatically in your default browser at `http://localhost:8501`

## 📁 Project Structure

```
PBL_Final/Project/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── config.py                       # Configuration settings
├── launch.py                       # Alternative launcher
├── run_tests.py                    # Test runner
├── README.md                       # This file
├── src/                            # Source code
│   ├── __init__.py
│   ├── algorithms/                 # Pathfinding algorithms
│   │   ├── __init__.py
│   │   ├── base_algorithm.py      # Base class for all algorithms
│   │   ├── bfs.py                 # Breadth-First Search
│   │   ├── dfs.py                 # Depth-First Search
│   │   ├── dijkstra.py            # Dijkstra's Algorithm
│   │   ├── astar.py               # A* Algorithm
│   │   ├── bellman_ford.py        # Bellman-Ford Algorithm
│   │   └── floyd_warshall.py      # Floyd-Warshall Algorithm
│   ├── graph/                      # Graph management
│   │   ├── __init__.py
│   │   ├── graph_manager.py       # Core graph operations
│   │   ├── graph_validator.py     # Graph validation
│   │   └── graph_generator.py     # Graph generation
│   ├── visualization/              # Visualization modules
│   │   ├── __init__.py
│   │   ├── graph_visualizer.py    # Graph visualization
│   │   ├── algorithm_visualizer.py # Algorithm visualization
│   │   └── performance_visualizer.py # Performance charts
│   ├── metrics/                    # Metrics and analysis
│   │   ├── __init__.py
│   │   ├── performance_tracker.py  # Performance tracking
│   │   ├── metrics_analyzer.py     # Metrics analysis
│   │   └── algorithm_comparator.py # Algorithm comparison
│   └── utils/                      # Utility functions
│       ├── __init__.py
│       └── helpers.py
├── tests/                          # Test files
├── data/                           # Sample data files
├── docs/                           # Documentation
├── logs/                           # Log files
└── venv/                           # Virtual environment (created on setup)
```

## 🎮 Usage Guide

### Creating a Graph

1. **Manual Input**:
   - Add nodes manually with positions
   - Add edges with weights
   - Support for positive and negative weights

2. **Random Generation**:
   - Generate random connected graphs
   - Control number of nodes and edges
   - Choose weight types (positive, negative, mixed)

3. **Import from File**:
   - Import graphs from JSON files
   - Automatic validation and error handling

### Running Algorithms

1. Set source and target nodes
2. Select algorithm(s) to run
3. Click "Run Algorithm(s)"
4. View results and visualization

### Viewing Results

- **Visualization**: Interactive graph with highlighted path
- **Metrics**: Detailed performance statistics
- **Comparison**: Side-by-side algorithm comparison
- **Step-by-Step**: Animated algorithm execution

## 🔧 Configuration

Edit `config.py` to customize:
- Default graph settings
- Visualization parameters
- Algorithm configurations
- UI preferences

## 🧪 Testing

Run tests with:
```powershell
python run_tests.py
```

Or with pytest:
```powershell
pytest tests/
```

## 🐛 Troubleshooting

### Port Already in Use
If port 8501 is in use, the app will automatically try the next available port.

### Import Errors
Make sure all dependencies are installed:
```powershell
pip install -r requirements.txt
```

### Activation Script Errors
If PowerShell scripts are disabled, enable them:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## 📊 Supported Algorithms

| Algorithm | Optimal | Negative Weights | Best For |
|-----------|---------|------------------|----------|
| BFS | ✗ | ✗ | Unweighted graphs |
| DFS | ✗ | ✗ | Path exploration |
| Dijkstra | ✓ | ✗ | Non-negative weights |
| A* | ✓ | ✗ | Weighted with heuristics |
| Bellman-Ford | ✓ | ✓ | Negative weights allowed |
| Floyd-Warshall | ✓ | ✓ | All-pairs shortest paths |

## 🎨 Features Highlights

- ✅ Edge weights visualization
- ✅ Manual input with weight options
- ✅ JSON import/export
- ✅ Real-time performance tracking
- ✅ Algorithm step-by-step animation
- ✅ Comprehensive metrics analysis
- ✅ Export results to CSV/JSON
- ✅ Multiple graph generation methods
- ✅ Path validation and error handling
- ✅ Responsive UI with modern design

## 📝 License

This project is for educational purposes.

## 👥 Contributing

Feel free to submit issues or pull requests for improvements.

## 🙏 Acknowledgments

Built with Streamlit, NetworkX, and Plotly.

---

**Enjoy exploring graph algorithms! 🚀**
