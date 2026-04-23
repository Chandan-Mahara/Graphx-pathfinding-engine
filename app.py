

import streamlit as st
import pandas as pd
import numpy as np
import json
import time
from typing import Dict, List, Optional, Any
import logging


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


from src.graph import GraphManager, GraphValidator, GraphGenerator
from src.algorithms import (
    BFSAlgorithm, DFSAlgorithm, DijkstraAlgorithm, 
    AStarAlgorithm, BellmanFordAlgorithm, FloydWarshallAlgorithm
)
from src.visualization import GraphVisualizer, AlgorithmVisualizer, PerformanceVisualizer
from src.metrics import PerformanceTracker, AlgorithmComparator, MetricsAnalyzer


st.set_page_config(
    page_title="Professional Path Optimization",
    page_icon="🗺️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        margin-bottom: 2rem;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #667eea;
    }
    .success-message {
        background-color: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 0.5rem;
        border: 1px solid #c3e6cb;
    }
    .error-message {
        background-color: #f8d7da;
        color: #721c24;
        padding: 1rem;
        border-radius: 0.5rem;
        border: 1px solid #f5c6cb;
    }
</style>
""", unsafe_allow_html=True)

if 'graph_manager' not in st.session_state:
    st.session_state.graph_manager = GraphManager()
if 'algorithm_results' not in st.session_state:
    st.session_state.algorithm_results = []
if 'performance_tracker' not in st.session_state:
    st.session_state.performance_tracker = PerformanceTracker()
if 'current_step' not in st.session_state:
    st.session_state.current_step = 0
if 'is_executing' not in st.session_state:
    st.session_state.is_executing = False

def main():
    """Main application function."""
 
    st.markdown('<h1 class="main-header">🗺️ Professional Path Optimization</h1>', unsafe_allow_html=True)
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <p style="font-size: 1.2rem; color: #666;">
            Advanced graph algorithms with real-time visualization and performance analysis
        </p>
    </div>
    """, unsafe_allow_html=True)
    
  
    with st.sidebar:
        st.header("🎛️ Control Panel")
        
       
        st.subheader("📊 Graph Management")
        
      
        graph_option = st.selectbox(
            "Choose graph creation method:",
            ["Manual Input", "Random Generation", "Grid Graph", "Complete Graph", "Tree Graph", "Import from File"]
        )
        
        if graph_option == "Manual Input":
            manual_graph_input()
        elif graph_option == "Random Generation":
            random_graph_generation()
        elif graph_option == "Grid Graph":
            grid_graph_generation()
        elif graph_option == "Complete Graph":
            complete_graph_generation()
        elif graph_option == "Tree Graph":
            tree_graph_generation()
        elif graph_option == "Import from File":
            import_graph_from_file()
            
      
        st.subheader("🔍 Algorithm Selection")
        selected_algorithms = st.multiselect(
            "Select algorithms to run:",
            ["BFS", "DFS", "Dijkstra", "A*", "Bellman-Ford", "Floyd-Warshall"],
            default=["Dijkstra", "A*"]
        )
      
        st.subheader("⚙️ Execution Options")
        step_by_step = st.checkbox("Step-by-step execution", value=False)
        auto_play = st.checkbox("Auto-play visualization", value=True)
        play_speed = st.slider("Play speed (seconds per step)", 0.1, 2.0, 0.5)
        
        st.subheader("🚀 Actions")
        if st.button("▶️ Run Algorithms", type="primary"):
            run_algorithms(selected_algorithms, step_by_step)
            
        if st.button("🔄 Reset Graph"):
            reset_graph()
            
        if st.button("🔗 Create Connected Graph"):
            create_connected_graph()
            
        if st.button("📊 Export Results"):
            export_results()
            
    
    tab1, tab2, tab3, tab4 = st.tabs(["📈 Graph Visualization", "🔍 Algorithm Execution", "📊 Performance Analysis", "📋 Results Summary"])
    
    with tab1:
        show_graph_visualization()
        
    with tab2:
        show_algorithm_execution()
        
    with tab3:
        show_performance_analysis()
        
    with tab4:
        show_results_summary()

def manual_graph_input():
    """Handle manual graph input."""
    st.write("**Manual Graph Input**")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Add Nodes**")
        node_name = st.text_input("Node name:", key="node_name")
        if st.button("Add Node"):
            if node_name:
                st.session_state.graph_manager.add_node(node_name)
                st.success(f"Added node: {node_name}")
            else:
                st.error("Please enter a node name")
                
    with col2:
        st.write("**Add Edges**")
        col_a, col_b = st.columns(2)
        with col_a:
            source_node = st.selectbox("Source:", st.session_state.graph_manager.get_nodes(), key="source_node")
        with col_b:
            target_node = st.selectbox("Target:", st.session_state.graph_manager.get_nodes(), key="target_node")
        
        # Enhanced weight input with support for negative weights
        st.write("**Edge Weight**")
        weight_type = st.radio("Weight type:", ["Positive", "Negative", "Custom"], key="weight_type")
        
        if weight_type == "Positive":
            weight = st.number_input("Weight:", value=1.0, min_value=0.1, step=0.1, key="edge_weight_positive")
        elif weight_type == "Negative":
            weight = st.number_input("Weight:", value=-1.0, max_value=-0.1, step=0.1, key="edge_weight_negative")
        else:
            weight = st.number_input("Weight:", value=1.0, step=0.1, key="edge_weight_custom")
        
        # Show weight information
        if weight < 0:
            st.info("⚠️ Negative weight detected. Use Bellman-Ford algorithm for shortest path.")
        elif weight > 10:
            st.info("ℹ️ High weight edge - may affect pathfinding algorithms.")
        
        if st.button("Add Edge"):
            if source_node and target_node:
                if source_node == target_node:
                    st.error("Cannot add self-loop edge")
                else:
                    st.session_state.graph_manager.add_edge(source_node, target_node, weight)
                    st.success(f"Added edge: {source_node} -> {target_node} (weight: {weight})")
            else:
                st.error("Please select both source and target nodes")
                
  
    st.write("**Set Source and Target**")
    col_s, col_t = st.columns(2)
    with col_s:
        source = st.selectbox("Source node:", st.session_state.graph_manager.get_nodes(), key="source_select")
    with col_t:
        target = st.selectbox("Target node:", st.session_state.graph_manager.get_nodes(), key="target_select")
        
    if st.button("Set Source and Target"):
        if source and target:
            try:
                st.session_state.graph_manager.set_source_target(source, target)
                
                # Check if path exists
                from src.graph.graph_validator import GraphValidator
                path_exists, path = GraphValidator.check_path_exists(st.session_state.graph_manager)
                
                if path_exists:
                    st.success(f"Set source: {source}, target: {target}")
                    st.info(f"✅ Path exists: {' → '.join(path)}")
                else:
                    st.warning(f"Set source: {source}, target: {target}")
                    st.error("⚠️ No path exists between source and target nodes!")
                    st.info("💡 Try adding more edges or changing the source/target nodes.")
                    
            except ValueError as e:
                st.error(f"Error setting source and target: {e}")

def random_graph_generation():
    """Handle random graph generation."""
    st.write("**Random Graph Generation**")
    
    num_nodes = st.slider("Number of nodes:", 5, 50, 10)
    num_edges = st.slider("Number of edges:", num_nodes-1, num_nodes*(num_nodes-1), num_nodes*2)
    
    # Enhanced weight range selection
    weight_type = st.radio("Weight type:", ["Positive Only", "Negative Only", "Mixed", "Custom Range"], key="random_weight_type")
    
    if weight_type == "Positive Only":
        weight_range = st.slider("Weight range:", 0.1, 20.0, (1.0, 10.0))
    elif weight_type == "Negative Only":
        weight_range = st.slider("Weight range:", -20.0, -0.1, (-10.0, -1.0))
    elif weight_type == "Mixed":
        weight_range = st.slider("Weight range:", -10.0, 10.0, (-5.0, 5.0))
    else:
        min_weight = st.number_input("Minimum weight:", value=-5.0, step=0.1)
        max_weight = st.number_input("Maximum weight:", value=5.0, step=0.1)
        weight_range = (min_weight, max_weight)
    
    directed = st.checkbox("Directed graph", value=True)
    
    # Show warnings for negative weights
    if weight_range[0] < 0 or weight_range[1] < 0:
        st.warning("⚠️ Graph contains negative weights. Use Bellman-Ford algorithm for shortest path.")
    
    if st.button("Generate Random Graph"):
        try:
            generator = GraphGenerator()
            st.session_state.graph_manager = generator.generate_random_graph(
                num_nodes, num_edges, weight_range, directed
            )
            st.success(f"Generated random graph with {num_nodes} nodes and {num_edges} edges")
        except Exception as e:
            st.error(f"Error generating graph: {e}")

def grid_graph_generation():
    """Handle grid graph generation."""
    st.write("**Grid Graph Generation**")
    
    rows = st.slider("Rows:", 2, 20, 5)
    cols = st.slider("Columns:", 2, 20, 5)
    weight_range = st.slider("Weight range:", 1.0, 20.0, (1.0, 10.0))
    diagonal_edges = st.checkbox("Include diagonal edges", value=False)
    
    if st.button("Generate Grid Graph"):
        try:
            generator = GraphGenerator()
            st.session_state.graph_manager = generator.generate_grid_graph(
                rows, cols, weight_range, diagonal_edges
            )
            st.success(f"Generated {rows}x{cols} grid graph")
        except Exception as e:
            st.error(f"Error generating graph: {e}")

def complete_graph_generation():
    """Handle complete graph generation."""
    st.write("**Complete Graph Generation**")
    
    num_nodes = st.slider("Number of nodes:", 3, 20, 5)
    weight_range = st.slider("Weight range:", 1.0, 20.0, (1.0, 10.0))
    directed = st.checkbox("Directed graph", value=False)
    
    if st.button("Generate Complete Graph"):
        try:
            generator = GraphGenerator()
            st.session_state.graph_manager = generator.generate_complete_graph(
                num_nodes, weight_range, directed
            )
            st.success(f"Generated complete graph with {num_nodes} nodes")
        except Exception as e:
            st.error(f"Error generating graph: {e}")

def tree_graph_generation():
    """Handle tree graph generation."""
    st.write("**Tree Graph Generation**")
    
    num_nodes = st.slider("Number of nodes:", 3, 30, 10)
    branching_factor = st.slider("Branching factor:", 1, 5, 2)
    weight_range = st.slider("Weight range:", 1.0, 20.0, (1.0, 10.0))
    
    if st.button("Generate Tree Graph"):
        try:
            generator = GraphGenerator()
            st.session_state.graph_manager = generator.generate_tree_graph(
                num_nodes, branching_factor, weight_range
            )
            st.success(f"Generated tree graph with {num_nodes} nodes")
        except Exception as e:
            st.error(f"Error generating graph: {e}")

def import_graph_from_file():
    """Handle graph import from file."""
    st.write("**Import Graph from File**")
    
    file_type = st.selectbox("File type:", ["JSON", "CSV"])
    
    if file_type == "JSON":
        uploaded_file = st.file_uploader("Choose JSON file", type="json")
        if uploaded_file is not None:
            try:
                content = uploaded_file.read().decode('utf-8')
                data = json.loads(content)
                
                # Validate JSON structure
                required_fields = ['nodes', 'edges']
                if not all(field in data for field in required_fields):
                    st.error("Invalid JSON format. Required fields: nodes, edges")
                    return
                
                # Create temporary file and import
                import tempfile
                with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
                    f.write(content)
                    temp_path = f.name
                
                # Import the graph
                st.session_state.graph_manager.import_from_json(temp_path)
                
                # Show import summary
                graph_info = st.session_state.graph_manager.get_graph_info()
                st.success(f"Graph imported successfully!")
                st.info(f"**Import Summary:**\n"
                       f"- Nodes: {graph_info['num_nodes']}\n"
                       f"- Edges: {graph_info['num_edges']}\n"
                       f"- Directed: {graph_info['is_directed']}\n"
                       f"- Has negative weights: {'Yes' if graph_info['has_negative_weights'] else 'No'}\n"
                       f"- Connected: {'Yes' if graph_info['is_connected'] else 'No'}")
                
                # Clean up temporary file
                import os
                os.unlink(temp_path)
                
            except json.JSONDecodeError as e:
                st.error(f"Invalid JSON format: {e}")
            except Exception as e:
                st.error(f"Error importing graph: {e}")
                
    elif file_type == "CSV":
        col1, col2 = st.columns(2)
        with col1:
            nodes_file = st.file_uploader("Nodes CSV file", type="csv")
        with col2:
            edges_file = st.file_uploader("Edges CSV file", type="csv")
            
        if nodes_file is not None and edges_file is not None:
            try:
                import tempfile
                with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
                    f.write(nodes_file.read().decode('utf-8'))
                    nodes_path = f.name
                with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
                    f.write(edges_file.read().decode('utf-8'))
                    edges_path = f.name
                    
                st.session_state.graph_manager.import_from_csv(nodes_path, edges_path)
                
                # Show import summary
                graph_info = st.session_state.graph_manager.get_graph_info()
                st.success(f"Graph imported successfully!")
                st.info(f"**Import Summary:**\n"
                       f"- Nodes: {graph_info['num_nodes']}\n"
                       f"- Edges: {graph_info['num_edges']}\n"
                       f"- Directed: {graph_info['is_directed']}\n"
                       f"- Has negative weights: {'Yes' if graph_info['has_negative_weights'] else 'No'}\n"
                       f"- Connected: {'Yes' if graph_info['is_connected'] else 'No'}")
                
                # Clean up temporary files
                import os
                os.unlink(nodes_path)
                os.unlink(edges_path)
                
            except Exception as e:
                st.error(f"Error importing graph: {e}")
    
    # Show example JSON format
    with st.expander("📋 Example JSON Format"):
        example_json = {
            "directed": True,
            "nodes": [
                ["A", {}],
                ["B", {}],
                ["C", {}]
            ],
            "edges": [
                ["A", "B", {"weight": 5.0}],
                ["B", "C", {"weight": -2.0}],
                ["C", "A", {"weight": 3.0}]
            ],
            "node_positions": {
                "A": [0, 0],
                "B": [100, 0],
                "C": [50, 100]
            },
            "source_node": "A",
            "target_node": "C"
        }
        st.code(json.dumps(example_json, indent=2), language="json")

def run_algorithms(selected_algorithms: List[str], step_by_step: bool):
    """Run selected algorithms."""
    if not selected_algorithms:
        st.error("Please select at least one algorithm")
        return
        
    if st.session_state.graph_manager.graph.number_of_nodes() == 0:
        st.error("Please create or load a graph first")
        return
    
    # Check if source and target are set
    source, target = st.session_state.graph_manager.get_source_target()
    if not source or not target:
        st.error("Please set source and target nodes first")
        return
    
    # Check if path exists
    from src.graph.graph_validator import GraphValidator
    path_exists, path = GraphValidator.check_path_exists(st.session_state.graph_manager)
    if not path_exists:
        st.error("⚠️ No path exists between source and target nodes!")
        st.info("💡 Please add edges to connect the source and target nodes, or change the source/target selection.")
        return
        
    # Validate graph
    validator = GraphValidator()
    is_valid, errors = validator.validate_graph_for_algorithm(
        st.session_state.graph_manager, "dijkstra"  # Use dijkstra as reference
    )
    
    if not is_valid:
        st.error(f"Graph validation failed: {', '.join(errors)}")
        return
        
    # Clear previous results
    st.session_state.algorithm_results = []
    
    # Progress bar
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    # Run algorithms
    for i, algorithm_name in enumerate(selected_algorithms):
        status_text.text(f"Running {algorithm_name}...")
        
        try:
            # Create algorithm instance
            if algorithm_name == "BFS":
                algorithm = BFSAlgorithm(st.session_state.graph_manager)
            elif algorithm_name == "DFS":
                algorithm = DFSAlgorithm(st.session_state.graph_manager)
            elif algorithm_name == "Dijkstra":
                algorithm = DijkstraAlgorithm(st.session_state.graph_manager)
            elif algorithm_name == "A*":
                algorithm = AStarAlgorithm(st.session_state.graph_manager)
            elif algorithm_name == "Bellman-Ford":
                algorithm = BellmanFordAlgorithm(st.session_state.graph_manager)
            elif algorithm_name == "Floyd-Warshall":
                algorithm = FloydWarshallAlgorithm(st.session_state.graph_manager)
            else:
                continue
                
            # Start performance tracking
            st.session_state.performance_tracker.start_tracking(algorithm_name, st.session_state.graph_manager)
            
            # Execute algorithm
            result = algorithm.execute(step_by_step=step_by_step)
            
            # Finish performance tracking
            performance_profile = st.session_state.performance_tracker.finish_tracking(result)
            
            # Store results
            result_dict = {
                'algorithm_name': result.algorithm_name,
                'path': result.path,
                'total_cost': result.total_cost,
                'execution_time': result.execution_time,
                'nodes_visited': result.nodes_visited,
                'edges_explored': result.edges_explored,
                'memory_usage': result.memory_usage,
                'success': result.success,
                'error_message': result.error_message,
                'steps': result.steps,
                'performance_profile': performance_profile
            }
            
            st.session_state.algorithm_results.append(result_dict)
            
        except Exception as e:
            st.error(f"Error running {algorithm_name}: {e}")
            
        # Update progress
        progress_bar.progress((i + 1) / len(selected_algorithms))
        
    status_text.text("Algorithm execution completed!")
    st.success(f"Successfully ran {len(st.session_state.algorithm_results)} algorithms")

def reset_graph():
    """Reset the graph."""
    st.session_state.graph_manager.clear()
    st.session_state.algorithm_results = []
    st.session_state.current_step = 0
    st.session_state.is_executing = False
    st.success("Graph and results reset")

def create_connected_graph():
    """Create a simple connected graph for testing."""
    from src.graph.graph_generator import GraphGenerator
    
    try:
        # Create a simple connected graph
        st.session_state.graph_manager = GraphGenerator.generate_random_graph(
            num_nodes=5,
            num_edges=8,
            weight_range=(1.0, 10.0),
            directed=True,
            connected=True
        )
        st.success("✅ Created a connected graph with 5 nodes and 8 edges")
        st.info("Source and target nodes have been automatically set.")
        
        # Show the path
        source, target = st.session_state.graph_manager.get_source_target()
        st.info(f"Source: {source}, Target: {target}")
        
    except Exception as e:
        st.error(f"Error creating connected graph: {e}")

def export_results():
    """Export results to file."""
    if not st.session_state.algorithm_results:
        st.error("No results to export")
        return
        
    # Prepare export data
    export_data = []
    for result in st.session_state.algorithm_results:
        export_data.append({
            'algorithm_name': result['algorithm_name'],
            'path': result['path'],
            'total_cost': result['total_cost'],
            'execution_time': result['execution_time'],
            'nodes_visited': result['nodes_visited'],
            'edges_explored': result['edges_explored'],
            'memory_usage': result['memory_usage'],
            'success': result['success']
        })
        
    # Convert to DataFrame
    df = pd.DataFrame(export_data)
    
    # Download button
    csv = df.to_csv(index=False)
    st.download_button(
        label="📥 Download Results as CSV",
        data=csv,
        file_name="algorithm_results.csv",
        mime="text/csv"
    )

def show_graph_visualization():
    """Show graph visualization tab."""
    st.header("📈 Graph Visualization")
    
    if st.session_state.graph_manager.graph.number_of_nodes() == 0:
        st.info("No graph data available. Please create or load a graph using the sidebar.")
        return
    
    # Show graph connectivity status
    source, target = st.session_state.graph_manager.get_source_target()
    if source and target:
        from src.graph.graph_validator import GraphValidator
        path_exists, path = GraphValidator.check_path_exists(st.session_state.graph_manager)
        
        if path_exists:
            st.success(f"✅ Path exists from {source} to {target}: {' → '.join(path)}")
        else:
            st.error(f"❌ No path exists from {source} to {target}")
            st.info("💡 **Suggestions:**")
            st.info("• Add more edges to connect the nodes")
            st.info("• Change source or target nodes")
            st.info("• Use 'Random Generation' to create a connected graph")
        
    # Graph information
    graph_info = st.session_state.graph_manager.get_graph_info()
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Nodes", graph_info['num_nodes'])
    with col2:
        st.metric("Edges", graph_info['num_edges'])
    with col3:
        st.metric("Density", f"{graph_info['density']:.3f}")
    with col4:
        st.metric("Connected", "Yes" if graph_info['is_connected'] else "No")
        
    # Visualization options
    col1, col2 = st.columns(2)
    with col1:
        show_weights = st.checkbox("Show edge weights", value=True)
        show_labels = st.checkbox("Show node labels", value=True)
    with col2:
        layout_type = st.selectbox("Layout type:", ["spring", "circular", "hierarchical"])
        
    # Highlight options
    highlight_path = None
    if st.session_state.algorithm_results:
        selected_algorithm = st.selectbox(
            "Highlight path from:",
            [r['algorithm_name'] for r in st.session_state.algorithm_results if r['success']],
            key="path_highlight"
        )
        if selected_algorithm:
            for result in st.session_state.algorithm_results:
                if result['algorithm_name'] == selected_algorithm and result['success']:
                    highlight_path = result['path']
                    break
                    
    # Create visualization
    visualizer = GraphVisualizer()
    fig = visualizer.create_graph_visualization(
        st.session_state.graph_manager,
        highlight_path=highlight_path,
        show_weights=show_weights,
        show_labels=show_labels,
        layout_type=layout_type
    )
    
    st.plotly_chart(fig, use_container_width=True)

def show_algorithm_execution():
    """Show algorithm execution tab."""
    st.header("🔍 Algorithm Execution")
    
    if not st.session_state.algorithm_results:
        st.info("No algorithm results available. Please run algorithms using the sidebar.")
        return
        
    # Algorithm selection
    selected_algorithm = st.selectbox(
        "Select algorithm to view:",
        [r['algorithm_name'] for r in st.session_state.algorithm_results],
        key="execution_algorithm"
    )
    
    # Get selected result
    selected_result = None
    for result in st.session_state.algorithm_results:
        if result['algorithm_name'] == selected_algorithm:
            selected_result = result
            break
            
    if not selected_result:
        return
        
    # Algorithm information
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Execution Time", f"{selected_result['execution_time']:.3f}s")
    with col2:
        st.metric("Nodes Visited", selected_result['nodes_visited'])
    with col3:
        st.metric("Edges Explored", selected_result['edges_explored'])
    with col4:
        st.metric("Success", "Yes" if selected_result['success'] else "No")
        
    # Path information
    if selected_result['success'] and selected_result['path']:
        st.subheader("📍 Found Path")
        path_str = " → ".join(selected_result['path'])
        st.code(path_str)
        st.metric("Path Cost", f"{selected_result['total_cost']:.2f}")
    else:
        st.error("No path found or algorithm failed")
        if selected_result['error_message']:
            st.error(f"Error: {selected_result['error_message']}")
            
    # Step-by-step visualization
    if selected_result['steps']:
        st.subheader("📊 Execution Steps")
        
        # Step navigation
        col1, col2, col3 = st.columns([1, 2, 1])
        with col1:
            if st.button("⏮️ Previous"):
                st.session_state.current_step = max(0, st.session_state.current_step - 1)
        with col2:
            st.write(f"Step {st.session_state.current_step + 1} of {len(selected_result['steps'])}")
        with col3:
            if st.button("⏭️ Next"):
                st.session_state.current_step = min(len(selected_result['steps']) - 1, st.session_state.current_step + 1)
                
        # Current step visualization
        if 0 <= st.session_state.current_step < len(selected_result['steps']):
            current_step = selected_result['steps'][st.session_state.current_step]
            
            # Step information
            st.write(f"**Step Type:** {current_step.step_type.value}")
            st.write(f"**Message:** {current_step.message}")
            
            # Create step visualization
            algorithm_visualizer = AlgorithmVisualizer()
            step_fig = algorithm_visualizer.create_step_visualization(
                current_step, st.session_state.graph_manager
            )
            st.plotly_chart(step_fig, use_container_width=True)

def show_performance_analysis():
    """Show performance analysis tab."""
    st.header("📊 Performance Analysis")
    
    if not st.session_state.algorithm_results:
        st.info("No algorithm results available. Please run algorithms using the sidebar.")
        return
        
    # Performance comparison chart
    st.subheader("📈 Algorithm Comparison")
    
    # Prepare data for comparison
    comparison_data = []
    for result in st.session_state.algorithm_results:
        comparison_data.append({
            'algorithm_name': result['algorithm_name'],
            'execution_time': result['execution_time'],
            'nodes_visited': result['nodes_visited'],
            'total_cost': result['total_cost'] if result['total_cost'] is not None else 0,
            'memory_usage': result['memory_usage'],
            'success': result['success']
        })
        
    # Create comparison chart
    performance_visualizer = PerformanceVisualizer()
    comparison_fig = performance_visualizer.create_algorithm_comparison_chart(comparison_data)
    st.plotly_chart(comparison_fig, use_container_width=True)
    
    # Detailed performance metrics
    st.subheader("📋 Detailed Metrics")
    
    # Create metrics DataFrame
    metrics_data = []
    for result in st.session_state.algorithm_results:
        metrics_data.append({
            'Algorithm': result['algorithm_name'],
            'Execution Time (s)': f"{result['execution_time']:.3f}",
            'Nodes Visited': result['nodes_visited'],
            'Edges Explored': result['edges_explored'],
            'Memory Usage (bytes)': result['memory_usage'],
            'Path Cost': f"{result['total_cost']:.2f}" if result['total_cost'] is not None else "N/A",
            'Success': "Yes" if result['success'] else "No"
        })
        
    metrics_df = pd.DataFrame(metrics_data)
    st.dataframe(metrics_df, use_container_width=True)
    
    # Performance analysis
    if len(st.session_state.algorithm_results) > 1:
        st.subheader("🔍 Performance Analysis")
        
        # Algorithm comparison
        comparator = AlgorithmComparator()
        graph_info = st.session_state.graph_manager.get_graph_info()
        comparison_summary = comparator.compare_algorithms(comparison_data, graph_info)
        
        # Display comparison results
        col1, col2 = st.columns(2)
        with col1:
            st.write("**🏆 Best Performers**")
            st.write(f"• **Overall Best:** {comparison_summary.best_overall}")
            st.write(f"• **Fastest:** {comparison_summary.fastest}")
            st.write(f"• **Most Memory Efficient:** {comparison_summary.most_memory_efficient}")
            
        with col2:
            st.write("**📊 Recommendations**")
            for recommendation in comparison_summary.recommendations:
                st.write(f"• {recommendation}")

def show_results_summary():
    """Show results summary tab."""
    st.header("📋 Results Summary")
    
    if not st.session_state.algorithm_results:
        st.info("No algorithm results available. Please run algorithms using the sidebar.")
        return
        
    # Summary statistics
    st.subheader("📊 Summary Statistics")
    
    total_algorithms = len(st.session_state.algorithm_results)
    successful_algorithms = sum(1 for r in st.session_state.algorithm_results if r['success'])
    total_execution_time = sum(r['execution_time'] for r in st.session_state.algorithm_results)
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Algorithms", total_algorithms)
    with col2:
        st.metric("Successful", successful_algorithms)
    with col3:
        st.metric("Success Rate", f"{(successful_algorithms/total_algorithms)*100:.1f}%")
    with col4:
        st.metric("Total Time", f"{total_execution_time:.3f}s")
        
    # Algorithm results table
    st.subheader("📋 Algorithm Results")
    
    results_data = []
    for result in st.session_state.algorithm_results:
        results_data.append({
            'Algorithm': result['algorithm_name'],
            'Status': "✅ Success" if result['success'] else "❌ Failed",
            'Execution Time': f"{result['execution_time']:.3f}s",
            'Nodes Visited': result['nodes_visited'],
            'Path Length': len(result['path']) if result['path'] else 0,
            'Path Cost': f"{result['total_cost']:.2f}" if result['total_cost'] is not None else "N/A",
            'Error': result['error_message'] if result['error_message'] else ""
        })
        
    results_df = pd.DataFrame(results_data)
    st.dataframe(results_df, use_container_width=True)
    
    # Export options
    st.subheader("📤 Export Options")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("📥 Download Results CSV"):
            csv = results_df.to_csv(index=False)
            st.download_button(
                label="Download CSV",
                data=csv,
                file_name="algorithm_results.csv",
                mime="text/csv"
            )
            
    with col2:
        if st.button("📄 Download Full Report"):
            # Create comprehensive report
            report = {
                'graph_info': st.session_state.graph_manager.get_graph_info(),
                'algorithm_results': st.session_state.algorithm_results,
                'timestamp': time.time()
            }
            
            json_report = json.dumps(report, indent=2, default=str)
            st.download_button(
                label="Download JSON Report",
                data=json_report,
                file_name="full_report.json",
                mime="application/json"
            )

if __name__ == "__main__":
    main()
