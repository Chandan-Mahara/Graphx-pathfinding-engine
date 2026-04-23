
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from typing import List, Dict, Optional, Any, Tuple
import logging

logger = logging.getLogger(__name__)


class AlgorithmVisualizer:
   
    
    def __init__(self, width: int = 800, height: int = 600):
        """
        Initialize the algorithm visualizer.
        
        Args:
            width: Width of the visualization
            height: Height of the visualization
        """
        self.width = width
        self.height = height
        
    def create_step_visualization(self, step, graph_manager) -> go.Figure:
        """
        Create visualization for a single algorithm step.
        
        Args:
            step: AlgorithmStep object
            graph_manager: GraphManager instance
            
        Returns:
            Plotly figure object
        """
        fig = go.Figure()
        
        # Create subplot layout
        from plotly.subplots import make_subplots
        
        subplot_titles = [
            "Graph State",
            "Queue/Priority Queue State",
            "Distance Updates",
            "Step Information"
        ]
        
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=subplot_titles,
            specs=[[{"type": "scatter"}, {"type": "bar"}],
                   [{"type": "bar"}, {"type": "table"}]],
            vertical_spacing=0.1,
            horizontal_spacing=0.1
        )
        
        # 1. Graph state (top-left)
        self._add_graph_state_subplot(fig, step, graph_manager, row=1, col=1)
        
        # 2. Queue state (top-right)
        self._add_queue_state_subplot(fig, step, row=1, col=2)
        
        # 3. Distance updates (bottom-left)
        self._add_distance_subplot(fig, step, row=2, col=1)
        
        # 4. Step information (bottom-right)
        self._add_step_info_subplot(fig, step, row=2, col=2)
        
        # Update layout
        fig.update_layout(
            title=f"Algorithm Step {step.step_number}: {step.step_type.value}",
            showlegend=False,
            width=self.width,
            height=self.height
        )
        
        return fig
        
    def _add_graph_state_subplot(self, fig, step, graph_manager, row: int, col: int):
        """Add graph state visualization to subplot."""
        # This would integrate with the graph visualizer
        # For now, create a simple representation
        
        nodes = list(graph_manager.get_nodes())
        if not nodes:
            return
            
        # Create simple node positions
        pos = {}
        for i, node in enumerate(nodes):
            angle = 2 * 3.14159 * i / len(nodes)
            pos[node] = (100 * (1 + 0.5 * (i % 2)) * (1 if i < len(nodes)/2 else -1), 
                        100 * (1 + 0.5 * (i % 2)) * (1 if i % 2 == 0 else -1))
        
        # Add edges
        edge_x, edge_y = [], []
        for u, v, _ in graph_manager.get_edges():
            x0, y0 = pos[u]
            x1, y1 = pos[v]
            edge_x.extend([x0, x1, None])
            edge_y.extend([y0, y1, None])
            
        fig.add_trace(
            go.Scatter(x=edge_x, y=edge_y, mode='lines', line=dict(color='lightgray', width=1)),
            row=row, col=col
        )
        
        # Add nodes
        node_x, node_y, node_text, node_colors = [], [], [], []
        for node in nodes:
            x, y = pos[node]
            node_x.append(x)
            node_y.append(y)
            node_text.append(node)
            
            # Color based on step state
            if step.current_node == node:
                node_colors.append('red')
            elif node in step.visited_nodes:
                node_colors.append('lightblue')
            else:
                node_colors.append('lightgray')
                
        fig.add_trace(
            go.Scatter(
                x=node_x, y=node_y, mode='markers+text',
                marker=dict(size=20, color=node_colors),
                text=node_text, textposition="middle center",
                name="Nodes"
            ),
            row=row, col=col
        )
        
        fig.update_xaxes(showgrid=False, zeroline=False, showticklabels=False, row=row, col=col)
        fig.update_yaxes(showgrid=False, zeroline=False, showticklabels=False, row=row, col=col)
        
    def _add_queue_state_subplot(self, fig, step, row: int, col: int):
        """Add queue/priority queue state visualization."""
        if not step.queue_state:
            fig.add_annotation(
                text="Queue is empty",
                xref=f"x{row}{col}", yref=f"y{row}{col}",
                x=0.5, y=0.5, showarrow=False,
                row=row, col=col
            )
            return
            
        # Extract queue data
        queue_items = step.queue_state
        if isinstance(queue_items[0], tuple):
            labels = [item[0] for item in queue_items]
            values = [item[1] for item in queue_items]
        else:
            labels = [str(item) for item in queue_items]
            values = [1] * len(queue_items)
            
        fig.add_trace(
            go.Bar(x=labels, y=values, name="Queue State"),
            row=row, col=col
        )
        
        fig.update_xaxes(title_text="Queue Items", row=row, col=col)
        fig.update_yaxes(title_text="Priority/Value", row=row, col=col)
        
    def _add_distance_subplot(self, fig, step, row: int, col: int):
        """Add distance updates visualization."""
        if not step.distances:
            fig.add_annotation(
                text="No distance data",
                xref=f"x{row}{col}", yref=f"y{row}{col}",
                x=0.5, y=0.5, showarrow=False,
                row=row, col=col
            )
            return
            
        # Create distance bar chart
        nodes = list(step.distances.keys())
        distances = list(step.distances.values())
        
        # Color bars based on whether distance was updated
        colors = ['red' if d != float('inf') else 'lightgray' for d in distances]
        
        fig.add_trace(
            go.Bar(x=nodes, y=distances, marker_color=colors, name="Distances"),
            row=row, col=col
        )
        
        fig.update_xaxes(title_text="Nodes", row=row, col=col)
        fig.update_yaxes(title_text="Distance", row=row, col=col)
        
    def _add_step_info_subplot(self, fig, step, row: int, col: int):
        """Add step information table."""
        info_data = [
            ["Step Number", str(step.step_number)],
            ["Step Type", step.step_type.value],
            ["Current Node", step.current_node or "None"],
            ["Visited Nodes", str(len(step.visited_nodes))],
            ["Execution Time", f"{step.execution_time:.3f}s"],
            ["Message", step.message[:50] + "..." if len(step.message) > 50 else step.message]
        ]
        
        fig.add_trace(
            go.Table(
                header=dict(values=["Property", "Value"], fill_color="lightblue"),
                cells=dict(values=list(zip(*info_data)), fill_color="white")
            ),
            row=row, col=col
        )
        
    def create_execution_timeline(self, steps: List[Any]) -> go.Figure:
        """
        Create execution timeline visualization.
        
        Args:
            steps: List of AlgorithmStep objects
            
        Returns:
            Plotly figure object
        """
        if not steps:
            return self._create_empty_figure()
            
        # Prepare data
        step_numbers = [step.step_number for step in steps]
        execution_times = [step.execution_time for step in steps]
        step_types = [step.step_type.value for step in steps]
        current_nodes = [step.current_node or "None" for step in steps]
        
        # Create timeline
        fig = go.Figure()
        
        # Add execution time line
        fig.add_trace(go.Scatter(
            x=step_numbers,
            y=execution_times,
            mode='lines+markers',
            name='Execution Time',
            line=dict(color='blue', width=2),
            marker=dict(size=8)
        ))
        
        # Add step type annotations
        for i, (step_num, step_type, node) in enumerate(zip(step_numbers, step_types, current_nodes)):
            fig.add_annotation(
                x=step_num,
                y=execution_times[i],
                text=f"{step_type}<br>{node}",
                showarrow=True,
                arrowhead=2,
                arrowsize=1,
                arrowwidth=2,
                arrowcolor="gray",
                ax=0,
                ay=-40
            )
            
        fig.update_layout(
            title="Algorithm Execution Timeline",
            xaxis_title="Step Number",
            yaxis_title="Execution Time (seconds)",
            width=self.width,
            height=self.height
        )
        
        return fig
        
    def create_queue_evolution_chart(self, steps: List[Any]) -> go.Figure:
        """
        Create queue evolution visualization.
        
        Args:
            steps: List of AlgorithmStep objects
            
        Returns:
            Plotly figure object
        """
        if not steps:
            return self._create_empty_figure()
            
        # Prepare data
        step_numbers = []
        queue_sizes = []
        queue_contents = []
        
        for step in steps:
            if step.queue_state is not None:
                step_numbers.append(step.step_number)
                queue_sizes.append(len(step.queue_state))
                queue_contents.append([item[0] if isinstance(item, tuple) else str(item) 
                                     for item in step.queue_state])
        
        if not step_numbers:
            return self._create_empty_figure()
            
        # Create heatmap data
        all_nodes = set()
        for content in queue_contents:
            all_nodes.update(content)
        all_nodes = sorted(list(all_nodes))
        
        # Create binary matrix (1 if node in queue, 0 if not)
        matrix = []
        for content in queue_contents:
            row = [1 if node in content else 0 for node in all_nodes]
            matrix.append(row)
            
        # Create heatmap
        fig = go.Figure(data=go.Heatmap(
            z=matrix,
            x=all_nodes,
            y=step_numbers,
            colorscale='Blues',
            showscale=True
        ))
        
        fig.update_layout(
            title="Queue Evolution Over Time",
            xaxis_title="Nodes",
            yaxis_title="Step Number",
            width=self.width,
            height=self.height
        )
        
        return fig
        
    def create_distance_evolution_chart(self, steps: List[Any]) -> go.Figure:
        """
        Create distance evolution visualization.
        
        Args:
            steps: List of AlgorithmStep objects
            
        Returns:
            Plotly figure object
        """
        if not steps:
            return self._create_empty_figure()
            
        # Collect all unique nodes
        all_nodes = set()
        for step in steps:
            if step.distances:
                all_nodes.update(step.distances.keys())
        all_nodes = sorted(list(all_nodes))
        
        if not all_nodes:
            return self._create_empty_figure()
            
        # Create traces for each node
        fig = go.Figure()
        
        for node in all_nodes:
            step_numbers = []
            distances = []
            
            for step in steps:
                if step.distances and node in step.distances:
                    step_numbers.append(step.step_number)
                    dist = step.distances[node]
                    distances.append(dist if dist != float('inf') else None)
                    
            if step_numbers:
                fig.add_trace(go.Scatter(
                    x=step_numbers,
                    y=distances,
                    mode='lines+markers',
                    name=node,
                    line=dict(width=2)
                ))
                
        fig.update_layout(
            title="Distance Evolution Over Time",
            xaxis_title="Step Number",
            yaxis_title="Distance",
            width=self.width,
            height=self.height
        )
        
        return fig
        
    def _create_empty_figure(self) -> go.Figure:
        """Create an empty figure."""
        fig = go.Figure()
        fig.update_layout(
            title="No Data Available",
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            plot_bgcolor='white',
            width=self.width,
            height=self.height,
            annotations=[
                dict(
                    text="No data available for visualization.",
                    showarrow=False,
                    xref="paper", yref="paper",
                    x=0.5, y=0.5,
                    xanchor="center", yanchor="middle",
                    font=dict(size=16, color="gray")
                )
            ]
        )
        return fig
