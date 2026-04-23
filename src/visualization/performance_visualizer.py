

import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from typing import List, Dict, Optional, Any, Tuple
import logging

logger = logging.getLogger(__name__)


class PerformanceVisualizer:
   
    
    def __init__(self, width: int = 800, height: int = 600):
        """
        Initialize the performance visualizer.
        
        Args:
            width: Width of the visualization
            height: Height of the visualization
        """
        self.width = width
        self.height = height
        
    def create_algorithm_comparison_chart(self, results: List[Dict[str, Any]]) -> go.Figure:
        """
        Create comprehensive algorithm comparison chart.
        
        Args:
            results: List of algorithm results with metrics
            
        Returns:
            Plotly figure object
        """
        if not results:
            return self._create_empty_figure()
            
        # Prepare data
        algorithms = [r['algorithm_name'] for r in results]
        execution_times = [r['execution_time'] * 1000 for r in results]  # Convert to ms
        nodes_visited = [r['nodes_visited'] for r in results]
        path_costs = [r['total_cost'] if r['total_cost'] is not None else 0 for r in results]
        success_rates = [1 if r['success'] else 0 for r in results]
        
        # Create subplots
        from plotly.subplots import make_subplots
        
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=[
                "Execution Time (ms)",
                "Nodes Visited",
                "Path Cost",
                "Success Rate"
            ],
            specs=[[{"type": "bar"}, {"type": "bar"}],
                   [{"type": "bar"}, {"type": "bar"}]],
            vertical_spacing=0.15,
            horizontal_spacing=0.1
        )
        
        # Execution time
        fig.add_trace(
            go.Bar(x=algorithms, y=execution_times, name="Execution Time", 
                   marker_color='lightblue'),
            row=1, col=1
        )
        
        # Nodes visited
        fig.add_trace(
            go.Bar(x=algorithms, y=nodes_visited, name="Nodes Visited",
                   marker_color='lightgreen'),
            row=1, col=2
        )
        
        # Path cost
        fig.add_trace(
            go.Bar(x=algorithms, y=path_costs, name="Path Cost",
                   marker_color='lightcoral'),
            row=2, col=1
        )
        
        # Success rate
        fig.add_trace(
            go.Bar(x=algorithms, y=success_rates, name="Success Rate",
                   marker_color='lightyellow'),
            row=2, col=2
        )
        
        # Update layout
        fig.update_layout(
            title="Algorithm Performance Comparison",
            showlegend=False,
            width=self.width,
            height=self.height
        )
        
        # Update axes
        fig.update_xaxes(title_text="Algorithm", row=1, col=1)
        fig.update_yaxes(title_text="Time (ms)", row=1, col=1)
        
        fig.update_xaxes(title_text="Algorithm", row=1, col=2)
        fig.update_yaxes(title_text="Count", row=1, col=2)
        
        fig.update_xaxes(title_text="Algorithm", row=2, col=1)
        fig.update_yaxes(title_text="Cost", row=2, col=1)
        
        fig.update_xaxes(title_text="Algorithm", row=2, col=2)
        fig.update_yaxes(title_text="Rate", row=2, col=2)
        
        return fig
        
    def create_performance_over_time_chart(self, metrics_history: List[Dict[str, Any]]) -> go.Figure:
        """
        Create performance metrics over time chart.
        
        Args:
            metrics_history: List of metric snapshots over time
            
        Returns:
            Plotly figure object
        """
        if not metrics_history:
            return self._create_empty_figure()
            
        # Convert to DataFrame for easier manipulation
        df = pd.DataFrame(metrics_history)
        
        # Create line chart
        fig = go.Figure()
        
        # Add traces for each metric
        for column in df.columns:
            if column != 'timestamp':
                fig.add_trace(go.Scatter(
                    x=df.index,
                    y=df[column],
                    mode='lines+markers',
                    name=column,
                    line=dict(width=2)
                ))
                
        fig.update_layout(
            title="Performance Metrics Over Time",
            xaxis_title="Time Step",
            yaxis_title="Value",
            width=self.width,
            height=self.height
        )
        
        return fig
        
    def create_efficiency_analysis_chart(self, results: List[Dict[str, Any]]) -> go.Figure:
        """
        Create efficiency analysis chart.
        
        Args:
            results: List of algorithm results
            
        Returns:
            Plotly figure object
        """
        if not results:
            return self._create_empty_figure()
            
        # Calculate efficiency metrics
        algorithms = []
        efficiency_ratios = []
        time_per_node = []
        memory_efficiency = []
        
        for result in results:
            algorithms.append(result['algorithm_name'])
            
            # Efficiency ratio (path length / nodes visited)
            if result['nodes_visited'] > 0:
                efficiency_ratios.append(result['path_length'] / result['nodes_visited'])
            else:
                efficiency_ratios.append(0)
                
            # Time per node visited
            if result['nodes_visited'] > 0:
                time_per_node.append(result['execution_time'] / result['nodes_visited'])
            else:
                time_per_node.append(0)
                
            # Memory efficiency (approximate)
            memory_efficiency.append(result['memory_usage'])
            
        # Create scatter plot
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=efficiency_ratios,
            y=time_per_node,
            mode='markers+text',
            text=algorithms,
            textposition="top center",
            marker=dict(
                size=memory_efficiency,
                sizemode='diameter',
                sizeref=max(memory_efficiency) / 50,
                color=memory_efficiency,
                colorscale='Viridis',
                showscale=True,
                colorbar=dict(title="Memory Usage")
            ),
            name="Algorithms"
        ))
        
        fig.update_layout(
            title="Algorithm Efficiency Analysis",
            xaxis_title="Efficiency Ratio (Path Length / Nodes Visited)",
            yaxis_title="Time per Node (seconds)",
            width=self.width,
            height=self.height
        )
        
        return fig
        
    def create_statistical_summary_chart(self, results: List[Dict[str, Any]]) -> go.Figure:
        """
        Create statistical summary chart.
        
        Args:
            results: List of algorithm results
            
        Returns:
            Plotly figure object
        """
        if not results:
            return self._create_empty_figure()
            
        # Calculate statistics
        metrics = ['execution_time', 'nodes_visited', 'path_length', 'memory_usage']
        stats_data = {}
        
        for metric in metrics:
            values = [r[metric] for r in results if r[metric] is not None]
            if values:
                stats_data[metric] = {
                    'mean': np.mean(values),
                    'median': np.median(values),
                    'std': np.std(values),
                    'min': np.min(values),
                    'max': np.max(values)
                }
                
        # Create box plot
        fig = go.Figure()
        
        for metric, stats in stats_data.items():
            fig.add_trace(go.Box(
                y=[stats['mean'], stats['median'], stats['std'], stats['min'], stats['max']],
                name=metric.replace('_', ' ').title(),
                boxpoints='all',
                jitter=0.3,
                pointpos=-1.8
            ))
            
        fig.update_layout(
            title="Statistical Summary of Performance Metrics",
            yaxis_title="Value",
            width=self.width,
            height=self.height
        )
        
        return fig
        
    def create_heatmap_comparison(self, comparison_matrix: Dict[str, Dict[str, float]]) -> go.Figure:
        """
        Create heatmap comparison of algorithms.
        
        Args:
            comparison_matrix: Nested dictionary with algorithm comparisons
            
        Returns:
            Plotly figure object
        """
        if not comparison_matrix:
            return self._create_empty_figure()
            
        # Prepare data for heatmap
        algorithms = list(comparison_matrix.keys())
        matrix = []
        
        for alg1 in algorithms:
            row = []
            for alg2 in algorithms:
                if alg1 == alg2:
                    row.append(1.0)  # Perfect match with self
                elif alg2 in comparison_matrix[alg1]:
                    row.append(comparison_matrix[alg1][alg2])
                else:
                    row.append(0.0)  # No comparison data
            matrix.append(row)
            
        # Create heatmap
        fig = go.Figure(data=go.Heatmap(
            z=matrix,
            x=algorithms,
            y=algorithms,
            colorscale='RdYlBu_r',
            showscale=True,
            text=[[f"{val:.2f}" for val in row] for row in matrix],
            texttemplate="%{text}",
            textfont={"size": 10}
        ))
        
        fig.update_layout(
            title="Algorithm Comparison Heatmap",
            xaxis_title="Algorithm",
            yaxis_title="Algorithm",
            width=self.width,
            height=self.height
        )
        
        return fig
        
    def create_performance_distribution_chart(self, results: List[Dict[str, Any]]) -> go.Figure:
        """
        Create performance distribution chart.
        
        Args:
            results: List of algorithm results
            
        Returns:
            Plotly figure object
        """
        if not results:
            return self._create_empty_figure()
            
        # Prepare data
        algorithms = [r['algorithm_name'] for r in results]
        execution_times = [r['execution_time'] for r in results]
        
        # Create violin plot
        fig = go.Figure()
        
        fig.add_trace(go.Violin(
            y=execution_times,
            x=algorithms,
            box_visible=True,
            meanline_visible=True,
            name="Execution Time Distribution"
        ))
        
        fig.update_layout(
            title="Performance Distribution Analysis",
            xaxis_title="Algorithm",
            yaxis_title="Execution Time (seconds)",
            width=self.width,
            height=self.height
        )
        
        return fig
        
    def create_memory_usage_chart(self, results: List[Dict[str, Any]]) -> go.Figure:
        """
        Create memory usage analysis chart.
        
        Args:
            results: List of algorithm results
            
        Returns:
            Plotly figure object
        """
        if not results:
            return self._create_empty_figure()
            
        algorithms = [r['algorithm_name'] for r in results]
        memory_usage = [r['memory_usage'] for r in results]
        
        # Create pie chart
        fig = go.Figure(data=[go.Pie(
            labels=algorithms,
            values=memory_usage,
            hole=0.3
        )])
        
        fig.update_layout(
            title="Memory Usage Distribution",
            width=self.width,
            height=self.height
        )
        
        return fig
        
    def _create_empty_figure(self) -> go.Figure:
        """Create an empty figure."""
        fig = go.Figure()
        fig.update_layout(
            title="No Performance Data Available",
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            plot_bgcolor='white',
            width=self.width,
            height=self.height,
            annotations=[
                dict(
                    text="No performance data available for visualization.",
                    showarrow=False,
                    xref="paper", yref="paper",
                    x=0.5, y=0.5,
                    xanchor="center", yanchor="middle",
                    font=dict(size=16, color="gray")
                )
            ]
        )
        return fig
