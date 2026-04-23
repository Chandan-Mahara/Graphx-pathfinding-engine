

import plotly.graph_objects as go
import plotly.express as px
import networkx as nx
import numpy as np
from typing import List, Dict, Optional, Tuple, Any
import logging

logger = logging.getLogger(__name__)


class GraphVisualizer:
 
    
    def __init__(self, width: int = 800, height: int = 600):
        """
        Initialize the graph visualizer.
        
        Args:
            width: Width of the visualization
            height: Height of the visualization
        """
        self.width = width
        self.height = height
        self.layout = None
        
    def create_graph_visualization(
        self,
        graph_manager,
        highlight_path: Optional[List[str]] = None,
        highlight_nodes: Optional[List[str]] = None,
        highlight_edges: Optional[List[Tuple[str, str]]] = None,
        show_weights: bool = True,
        show_labels: bool = True,
        layout_type: str = "spring"
    ) -> go.Figure:
        """
        Create an interactive graph visualization.
        
        Args:
            graph_manager: GraphManager instance
            highlight_path: Path to highlight
            highlight_nodes: Nodes to highlight
            highlight_edges: Edges to highlight
            show_weights: Whether to show edge weights
            show_labels: Whether to show node labels
            layout_type: Layout algorithm ("spring", "circular", "hierarchical")
            
        Returns:
            Plotly figure object
        """
        graph = graph_manager.graph
        nodes = list(graph.nodes())
        edges = list(graph.edges())
        
        if not nodes:
            return self._create_empty_figure()
            
        # Get node positions
        pos = self._get_node_positions(graph_manager, layout_type)
        
        # Create edge traces
        edge_traces = self._create_edge_traces(
            graph_manager, pos, highlight_path, highlight_edges, show_weights
        )
        
        # Create node traces
        node_traces = self._create_node_traces(
            graph_manager, pos, highlight_path, highlight_nodes, show_labels
        )
        
        # Create figure
        fig = go.Figure(data=edge_traces + node_traces)
        
        # Prepare annotations
        annotations = [
            dict(
                text="Interactive graph visualization - hover over nodes and edges for details",
                showarrow=False,
                xref="paper", yref="paper",
                x=0.005, y=-0.002,
                xanchor="left", yanchor="bottom",
                font=dict(color="gray", size=12)
            )
        ]
        
        # Add weight annotations if they exist
        if hasattr(self, 'weight_annotations') and show_weights:
            annotations.extend(self.weight_annotations)
        
        # Update layout
        fig.update_layout(
            title="Graph Visualization",
            showlegend=False,
            hovermode='closest',
            margin=dict(b=20, l=5, r=5, t=40),
            annotations=annotations,
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            plot_bgcolor='white',
            width=self.width,
            height=self.height
        )
        
        return fig
        
    def _get_node_positions(self, graph_manager, layout_type: str) -> Dict[str, Tuple[float, float]]:
        """Get node positions using specified layout algorithm."""
        graph = graph_manager.graph
        nodes = list(graph.nodes())
        
        # Use existing positions if available
        if graph_manager.node_positions:
            return graph_manager.node_positions
            
        # Generate positions based on layout type
        if layout_type == "spring":
            pos = nx.spring_layout(graph, k=3, iterations=50)
        elif layout_type == "circular":
            pos = nx.circular_layout(graph)
        elif layout_type == "hierarchical":
            pos = nx.shell_layout(graph)
        else:
            pos = nx.spring_layout(graph)
            
        # Convert to our format
        return {node: (pos[node][0] * 200, pos[node][1] * 200) for node in nodes}
        
    def _create_edge_traces(
        self,
        graph_manager,
        pos: Dict[str, Tuple[float, float]],
        highlight_path: Optional[List[str]],
        highlight_edges: Optional[List[Tuple[str, str]]],
        show_weights: bool
    ) -> List[go.Scatter]:
        """Create edge traces for the graph."""
        traces = []
        graph = graph_manager.graph
        
        # Regular edges
        edge_x = []
        edge_y = []
        edge_info = []
        
        # Highlighted edges (path)
        path_edge_x = []
        path_edge_y = []
        path_edge_info = []
        
        # Highlighted edges (custom)
        custom_edge_x = []
        custom_edge_y = []
        custom_edge_info = []
        
        # Weight annotations
        weight_annotations = []
        
        for u, v, data in graph.edges(data=True):
            weight = data.get('weight', 1.0)
            x0, y0 = pos[u]
            x1, y1 = pos[v]
            
            # Calculate midpoint for weight label
            mid_x = (x0 + x1) / 2
            mid_y = (y0 + y1) / 2
            
            # Determine edge color based on weight
            if weight < 0:
                edge_color = 'red'
            elif weight > 10:
                edge_color = 'darkblue'
            else:
                edge_color = 'lightgray'
            
            edge_info_text = f"Edge: {u} → {v}<br>Weight: {weight:.2f}"
            
            # Determine edge category
            is_path_edge = (highlight_path and 
                          u in highlight_path and v in highlight_path and
                          abs(highlight_path.index(u) - highlight_path.index(v)) == 1)
            
            is_custom_edge = highlight_edges and (u, v) in highlight_edges
            
            if is_path_edge:
                path_edge_x.extend([x0, x1, None])
                path_edge_y.extend([y0, y1, None])
                path_edge_info.append(edge_info_text)
                # Add weight annotation for path edges
                if show_weights:
                    weight_annotations.append(dict(
                        x=mid_x, y=mid_y,
                        text=f"{weight:.1f}",
                        showarrow=False,
                        font=dict(color="red", size=10, family="Arial Black"),
                        bgcolor="white",
                        bordercolor="red",
                        borderwidth=1
                    ))
            elif is_custom_edge:
                custom_edge_x.extend([x0, x1, None])
                custom_edge_y.extend([y0, y1, None])
                custom_edge_info.append(edge_info_text)
                # Add weight annotation for custom highlighted edges
                if show_weights:
                    weight_annotations.append(dict(
                        x=mid_x, y=mid_y,
                        text=f"{weight:.1f}",
                        showarrow=False,
                        font=dict(color="orange", size=10, family="Arial Black"),
                        bgcolor="white",
                        bordercolor="orange",
                        borderwidth=1
                    ))
            else:
                edge_x.extend([x0, x1, None])
                edge_y.extend([y0, y1, None])
                edge_info.append(edge_info_text)
                # Add weight annotation for regular edges
                if show_weights:
                    weight_annotations.append(dict(
                        x=mid_x, y=mid_y,
                        text=f"{weight:.1f}",
                        showarrow=False,
                        font=dict(color=edge_color, size=9),
                        bgcolor="white",
                        bordercolor=edge_color,
                        borderwidth=1
                    ))
        
        # Regular edges trace
        if edge_x:
            traces.append(go.Scatter(
                x=edge_x, y=edge_y,
                line=dict(width=2, color='lightgray'),
                hoverinfo='text',
                hovertext=edge_info,
                mode='lines',
                name='Edges'
            ))
            
        # Path edges trace
        if path_edge_x:
            traces.append(go.Scatter(
                x=path_edge_x, y=path_edge_y,
                line=dict(width=4, color='red'),
                hoverinfo='text',
                hovertext=path_edge_info,
                mode='lines',
                name='Path'
            ))
            
        # Custom highlighted edges trace
        if custom_edge_x:
            traces.append(go.Scatter(
                x=custom_edge_x, y=custom_edge_y,
                line=dict(width=3, color='orange'),
                hoverinfo='text',
                hovertext=custom_edge_info,
                mode='lines',
                name='Highlighted'
            ))
        
        # Store weight annotations for later use
        self.weight_annotations = weight_annotations
            
        return traces
        
    def _create_node_traces(
        self,
        graph_manager,
        pos: Dict[str, Tuple[float, float]],
        highlight_path: Optional[List[str]],
        highlight_nodes: Optional[List[str]],
        show_labels: bool
    ) -> List[go.Scatter]:
        """Create node traces for the graph."""
        traces = []
        graph = graph_manager.graph
        source, target = graph_manager.get_source_target()
        
        # Separate nodes by category
        regular_nodes = []
        path_nodes = []
        source_nodes = []
        target_nodes = []
        custom_nodes = []
        
        for node in graph.nodes():
            x, y = pos[node]
            
            node_info = f"Node: {node}<br>"
            if source and node == source:
                node_info += "Source Node<br>"
            if target and node == target:
                node_info += "Target Node<br>"
                
            # Get node degree
            degree = graph.degree(node)
            node_info += f"Degree: {degree}"
            
            # Categorize node
            if source and node == source:
                source_nodes.append((x, y, node, node_info))
            elif target and node == target:
                target_nodes.append((x, y, node, node_info))
            elif highlight_path and node in highlight_path:
                path_nodes.append((x, y, node, node_info))
            elif highlight_nodes and node in highlight_nodes:
                custom_nodes.append((x, y, node, node_info))
            else:
                regular_nodes.append((x, y, node, node_info))
        
        # Create traces for each category
        if regular_nodes:
            x, y, labels, info = zip(*regular_nodes)
            traces.append(go.Scatter(
                x=x, y=y,
                mode='markers+text' if show_labels else 'markers',
                marker=dict(size=20, color='lightblue', line=dict(width=2, color='darkblue')),
                text=labels if show_labels else None,
                textposition="middle center",
                hoverinfo='text',
                hovertext=info,
                name='Nodes'
            ))
            
        if path_nodes:
            x, y, labels, info = zip(*path_nodes)
            traces.append(go.Scatter(
                x=x, y=y,
                mode='markers+text' if show_labels else 'markers',
                marker=dict(size=25, color='red', line=dict(width=3, color='darkred')),
                text=labels if show_labels else None,
                textposition="middle center",
                hoverinfo='text',
                hovertext=info,
                name='Path Nodes'
            ))
            
        if source_nodes:
            x, y, labels, info = zip(*source_nodes)
            traces.append(go.Scatter(
                x=x, y=y,
                mode='markers+text' if show_labels else 'markers',
                marker=dict(size=30, color='green', line=dict(width=3, color='darkgreen')),
                text=labels if show_labels else None,
                textposition="middle center",
                hoverinfo='text',
                hovertext=info,
                name='Source'
            ))
            
        if target_nodes:
            x, y, labels, info = zip(*target_nodes)
            traces.append(go.Scatter(
                x=x, y=y,
                mode='markers+text' if show_labels else 'markers',
                marker=dict(size=30, color='purple', line=dict(width=3, color='darkmagenta')),
                text=labels if show_labels else None,
                textposition="middle center",
                hoverinfo='text',
                hovertext=info,
                name='Target'
            ))
            
        if custom_nodes:
            x, y, labels, info = zip(*custom_nodes)
            traces.append(go.Scatter(
                x=x, y=y,
                mode='markers+text' if show_labels else 'markers',
                marker=dict(size=25, color='orange', line=dict(width=3, color='darkorange')),
                text=labels if show_labels else None,
                textposition="middle center",
                hoverinfo='text',
                hovertext=info,
                name='Highlighted'
            ))
            
        return traces
        
    def _create_empty_figure(self) -> go.Figure:
        """Create an empty figure when no graph data is available."""
        fig = go.Figure()
        fig.update_layout(
            title="No Graph Data",
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            plot_bgcolor='white',
            width=self.width,
            height=self.height,
            annotations=[
                dict(
                    text="No graph data available. Please create or load a graph.",
                    showarrow=False,
                    xref="paper", yref="paper",
                    x=0.5, y=0.5,
                    xanchor="center", yanchor="middle",
                    font=dict(size=16, color="gray")
                )
            ]
        )
        return fig
        
    def create_algorithm_comparison_chart(self, results: List[Dict[str, Any]]) -> go.Figure:
        """
        Create a comparison chart for multiple algorithm results.
        
        Args:
            results: List of algorithm results with metrics
            
        Returns:
            Plotly figure object
        """
        if not results:
            return self._create_empty_figure()
            
        algorithms = [r['algorithm_name'] for r in results]
        execution_times = [r['execution_time'] for r in results]
        nodes_visited = [r['nodes_visited'] for r in results]
        path_costs = [r['total_cost'] if r['total_cost'] is not None else 0 for r in results]
        
        fig = go.Figure()
        
        # Add execution time bar
        fig.add_trace(go.Bar(
            name='Execution Time (ms)',
            x=algorithms,
            y=[t * 1000 for t in execution_times],  # Convert to milliseconds
            yaxis='y',
            offsetgroup=1
        ))
        
        # Add nodes visited bar
        fig.add_trace(go.Bar(
            name='Nodes Visited',
            x=algorithms,
            y=nodes_visited,
            yaxis='y2',
            offsetgroup=2
        ))
        
        # Add path cost bar
        fig.add_trace(go.Bar(
            name='Path Cost',
            x=algorithms,
            y=path_costs,
            yaxis='y3',
            offsetgroup=3
        ))
        
        fig.update_layout(
            title='Algorithm Performance Comparison',
            xaxis_title='Algorithm',
            yaxis=dict(title='Execution Time (ms)', side='left'),
            yaxis2=dict(title='Nodes Visited', side='right', overlaying='y'),
            yaxis3=dict(title='Path Cost', side='right', overlaying='y', position=0.85),
            barmode='group',
            width=self.width,
            height=self.height
        )
        
        return fig
        
    def create_performance_metrics_chart(self, metrics: Dict[str, List[float]]) -> go.Figure:
        """
        Create a performance metrics chart.
        
        Args:
            metrics: Dictionary with metric names as keys and lists of values as values
            
        Returns:
            Plotly figure object
        """
        if not metrics:
            return self._create_empty_figure()
            
        fig = go.Figure()
        
        for metric_name, values in metrics.items():
            fig.add_trace(go.Scatter(
                y=values,
                mode='lines+markers',
                name=metric_name,
                line=dict(width=2)
            ))
            
        fig.update_layout(
            title='Performance Metrics Over Time',
            xaxis_title='Step',
            yaxis_title='Value',
            width=self.width,
            height=self.height
        )
        
        return fig
