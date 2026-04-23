"""
Metrics Analyzer - Advanced statistical analysis of algorithm performance.

This module provides statistical analysis, trend detection, and performance
prediction capabilities for pathfinding algorithm metrics.
"""

import numpy as np
import pandas as pd
from typing import List, Dict, Optional, Any, Tuple
from dataclasses import dataclass
import statistics
import logging

logger = logging.getLogger(__name__)


@dataclass
class StatisticalAnalysis:
    """Statistical analysis results for a metric."""
    mean: float
    median: float
    std_dev: float
    min_value: float
    max_value: float
    quartiles: Tuple[float, float, float]  # Q1, Q2, Q3
    outliers: List[float]
    confidence_interval: Tuple[float, float]


@dataclass
class TrendAnalysis:
    """Trend analysis results."""
    trend_direction: str  # "increasing", "decreasing", "stable"
    trend_strength: float  # 0-1, correlation coefficient
    trend_significance: bool
    predicted_next_value: Optional[float]


@dataclass
class PerformancePrediction:
    """Performance prediction results."""
    predicted_execution_time: float
    predicted_memory_usage: int
    predicted_nodes_visited: int
    confidence_level: float
    prediction_interval: Tuple[float, float]


class MetricsAnalyzer:
    """
    Advanced statistical analysis of algorithm performance metrics.
    
    Provides statistical analysis, trend detection, performance prediction,
    and correlation analysis for algorithm performance data.
    """
    
    def __init__(self):
        """Initialize the metrics analyzer."""
        self.analysis_history = []
        
    def analyze_metric_distribution(self, values: List[float]) -> StatisticalAnalysis:
        """
        Perform statistical analysis on a metric distribution.
        
        Args:
            values: List of metric values
            
        Returns:
            StatisticalAnalysis object
        """
        if not values:
            return self._create_empty_analysis()
            
        values_array = np.array(values)
        
        # Basic statistics
        mean = np.mean(values_array)
        median = np.median(values_array)
        std_dev = np.std(values_array)
        min_value = np.min(values_array)
        max_value = np.max(values_array)
        
        # Quartiles
        q1 = np.percentile(values_array, 25)
        q2 = np.percentile(values_array, 50)  # Same as median
        q3 = np.percentile(values_array, 75)
        quartiles = (q1, q2, q3)
        
        # Outliers (using IQR method)
        iqr = q3 - q1
        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr
        outliers = [v for v in values if v < lower_bound or v > upper_bound]
        
        # Confidence interval (95%)
        n = len(values)
        if n > 1:
            margin_error = 1.96 * (std_dev / np.sqrt(n))
            confidence_interval = (mean - margin_error, mean + margin_error)
        else:
            confidence_interval = (mean, mean)
            
        return StatisticalAnalysis(
            mean=mean,
            median=median,
            std_dev=std_dev,
            min_value=min_value,
            max_value=max_value,
            quartiles=quartiles,
            outliers=outliers,
            confidence_interval=confidence_interval
        )
        
    def analyze_trend(self, values: List[float], timestamps: Optional[List[float]] = None) -> TrendAnalysis:
        """
        Analyze trend in a time series of values.
        
        Args:
            values: List of values over time
            timestamps: Optional list of timestamps
            
        Returns:
            TrendAnalysis object
        """
        if len(values) < 2:
            return self._create_empty_trend()
            
        # Use indices as time if timestamps not provided
        if timestamps is None:
            timestamps = list(range(len(values)))
            
        # Calculate correlation coefficient
        correlation = np.corrcoef(timestamps, values)[0, 1]
        
        # Determine trend direction
        if correlation > 0.1:
            trend_direction = "increasing"
        elif correlation < -0.1:
            trend_direction = "decreasing"
        else:
            trend_direction = "stable"
            
        # Trend strength (absolute correlation)
        trend_strength = abs(correlation)
        
        # Trend significance (simple heuristic)
        trend_significance = trend_strength > 0.3
        
        # Predict next value using linear regression
        if len(values) >= 3:
            predicted_next_value = self._predict_next_value(timestamps, values)
        else:
            predicted_next_value = None
            
        return TrendAnalysis(
            trend_direction=trend_direction,
            trend_strength=trend_strength,
            trend_significance=trend_significance,
            predicted_next_value=predicted_next_value
        )
        
    def predict_performance(self, historical_data: List[Dict[str, Any]], 
                           graph_size: int) -> PerformancePrediction:
        """
        Predict algorithm performance for a given graph size.
        
        Args:
            historical_data: List of historical performance data
            graph_size: Target graph size for prediction
            
        Returns:
            PerformancePrediction object
        """
        if not historical_data:
            return self._create_empty_prediction()
            
        # Extract features and targets
        graph_sizes = [data.get('graph_size', 0) for data in historical_data]
        execution_times = [data.get('execution_time', 0) for data in historical_data]
        memory_usage = [data.get('memory_usage', 0) for data in historical_data]
        nodes_visited = [data.get('nodes_visited', 0) for data in historical_data]
        
        # Simple linear regression for prediction
        predicted_execution_time = self._linear_predict(graph_sizes, execution_times, graph_size)
        predicted_memory_usage = int(self._linear_predict(graph_sizes, memory_usage, graph_size))
        predicted_nodes_visited = int(self._linear_predict(graph_sizes, nodes_visited, graph_size))
        
        # Calculate confidence level based on data quality
        confidence_level = self._calculate_confidence_level(historical_data)
        
        # Prediction interval (rough estimate)
        if len(execution_times) > 1:
            std_error = np.std(execution_times)
            prediction_interval = (
                predicted_execution_time - 2 * std_error,
                predicted_execution_time + 2 * std_error
            )
        else:
            prediction_interval = (predicted_execution_time, predicted_execution_time)
            
        return PerformancePrediction(
            predicted_execution_time=predicted_execution_time,
            predicted_memory_usage=predicted_memory_usage,
            predicted_nodes_visited=predicted_nodes_visited,
            confidence_level=confidence_level,
            prediction_interval=prediction_interval
        )
        
    def analyze_correlations(self, metrics_data: List[Dict[str, Any]]) -> Dict[str, float]:
        """
        Analyze correlations between different metrics.
        
        Args:
            metrics_data: List of dictionaries containing metric values
            
        Returns:
            Dictionary of correlation coefficients
        """
        if not metrics_data or len(metrics_data) < 2:
            return {}
            
        # Convert to DataFrame for easier analysis
        df = pd.DataFrame(metrics_data)
        
        # Select numeric columns
        numeric_columns = df.select_dtypes(include=[np.number]).columns
        
        if len(numeric_columns) < 2:
            return {}
            
        # Calculate correlation matrix
        correlation_matrix = df[numeric_columns].corr()
        
        # Extract meaningful correlations (excluding self-correlations)
        correlations = {}
        for i, col1 in enumerate(numeric_columns):
            for j, col2 in enumerate(numeric_columns):
                if i < j:  # Only upper triangle
                    correlation = correlation_matrix.loc[col1, col2]
                    if not np.isnan(correlation):
                        correlations[f"{col1}_vs_{col2}"] = correlation
                        
        return correlations
        
    def detect_performance_anomalies(self, metrics_data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Detect performance anomalies in the data.
        
        Args:
            metrics_data: List of performance data points
            
        Returns:
            List of detected anomalies
        """
        if not metrics_data:
            return []
            
        anomalies = []
        
        # Analyze each metric for anomalies
        metrics = ['execution_time', 'memory_usage', 'nodes_visited']
        
        for metric in metrics:
            values = [data.get(metric, 0) for data in metrics_data if data.get(metric) is not None]
            
            if len(values) < 3:
                continue
                
            # Statistical analysis
            analysis = self.analyze_metric_distribution(values)
            
            # Find outliers
            for i, value in enumerate(values):
                if value in analysis.outliers:
                    anomalies.append({
                        'type': 'outlier',
                        'metric': metric,
                        'value': value,
                        'index': i,
                        'severity': 'high' if abs(value - analysis.mean) > 2 * analysis.std_dev else 'medium'
                    })
                    
        return anomalies
        
    def generate_performance_report(self, metrics_data: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Generate comprehensive performance report.
        
        Args:
            metrics_data: List of performance data points
            
        Returns:
            Comprehensive performance report
        """
        if not metrics_data:
            return {"error": "No data available for analysis"}
            
        report = {
            'summary': {},
            'statistical_analysis': {},
            'trend_analysis': {},
            'correlations': {},
            'anomalies': [],
            'recommendations': []
        }
        
        # Summary statistics
        report['summary'] = {
            'total_data_points': len(metrics_data),
            'algorithms_tested': len(set(data.get('algorithm_name', '') for data in metrics_data)),
            'date_range': self._get_date_range(metrics_data)
        }
        
        # Statistical analysis for each metric
        metrics = ['execution_time', 'memory_usage', 'nodes_visited', 'path_cost']
        for metric in metrics:
            values = [data.get(metric, 0) for data in metrics_data if data.get(metric) is not None]
            if values:
                report['statistical_analysis'][metric] = self.analyze_metric_distribution(values)
                
        # Trend analysis
        for metric in metrics:
            values = [data.get(metric, 0) for data in metrics_data if data.get(metric) is not None]
            if len(values) > 1:
                report['trend_analysis'][metric] = self.analyze_trend(values)
                
        # Correlations
        report['correlations'] = self.analyze_correlations(metrics_data)
        
        # Anomalies
        report['anomalies'] = self.detect_performance_anomalies(metrics_data)
        
        # Recommendations
        report['recommendations'] = self._generate_analysis_recommendations(report)
        
        return report
        
    def _predict_next_value(self, x_values: List[float], y_values: List[float]) -> float:
        """Predict next value using simple linear regression."""
        if len(x_values) < 2:
            return y_values[-1] if y_values else 0.0
            
        # Simple linear regression
        n = len(x_values)
        sum_x = sum(x_values)
        sum_y = sum(y_values)
        sum_xy = sum(x * y for x, y in zip(x_values, y_values))
        sum_x2 = sum(x * x for x in x_values)
        
        # Calculate slope and intercept
        slope = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x * sum_x)
        intercept = (sum_y - slope * sum_x) / n
        
        # Predict next value
        next_x = max(x_values) + 1
        return slope * next_x + intercept
        
    def _linear_predict(self, x_values: List[float], y_values: List[float], target_x: float) -> float:
        """Simple linear prediction."""
        if len(x_values) < 2:
            return y_values[0] if y_values else 0.0
            
        # Use numpy for linear regression
        coeffs = np.polyfit(x_values, y_values, 1)
        return np.polyval(coeffs, target_x)
        
    def _calculate_confidence_level(self, data: List[Dict[str, Any]]) -> float:
        """Calculate confidence level based on data quality."""
        if not data:
            return 0.0
            
        # Factors affecting confidence
        data_size_factor = min(len(data) / 10, 1.0)  # More data = higher confidence
        consistency_factor = self._calculate_consistency_factor(data)
        
        return (data_size_factor + consistency_factor) / 2
        
    def _calculate_consistency_factor(self, data: List[Dict[str, Any]]) -> float:
        """Calculate how consistent the data is."""
        if len(data) < 2:
            return 0.5
            
        # Calculate coefficient of variation for execution time
        execution_times = [d.get('execution_time', 0) for d in data]
        if not execution_times or np.mean(execution_times) == 0:
            return 0.5
            
        cv = np.std(execution_times) / np.mean(execution_times)
        # Lower CV = higher consistency = higher confidence
        return max(0.0, 1.0 - cv)
        
    def _get_date_range(self, data: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Get date range from data."""
        timestamps = [d.get('timestamp', 0) for d in data if d.get('timestamp')]
        if not timestamps:
            return {"start": None, "end": None}
            
        return {
            "start": min(timestamps),
            "end": max(timestamps)
        }
        
    def _generate_analysis_recommendations(self, report: Dict[str, Any]) -> List[str]:
        """Generate recommendations based on analysis results."""
        recommendations = []
        
        # Check for high variance
        for metric, analysis in report.get('statistical_analysis', {}).items():
            if analysis.std_dev > analysis.mean * 0.5:  # High coefficient of variation
                recommendations.append(f"High variance detected in {metric}. Consider investigating causes.")
                
        # Check for trends
        for metric, trend in report.get('trend_analysis', {}).items():
            if trend.trend_significance:
                recommendations.append(f"Significant {trend.trend_direction} trend detected in {metric}.")
                
        # Check for anomalies
        if report.get('anomalies'):
            high_severity_anomalies = [a for a in report['anomalies'] if a['severity'] == 'high']
            if high_severity_anomalies:
                recommendations.append(f"High severity anomalies detected: {len(high_severity_anomalies)}")
                
        # Check correlations
        correlations = report.get('correlations', {})
        strong_correlations = {k: v for k, v in correlations.items() if abs(v) > 0.7}
        if strong_correlations:
            recommendations.append(f"Strong correlations found: {list(strong_correlations.keys())}")
            
        return recommendations
        
    def _create_empty_analysis(self) -> StatisticalAnalysis:
        """Create empty statistical analysis."""
        return StatisticalAnalysis(
            mean=0.0, median=0.0, std_dev=0.0,
            min_value=0.0, max_value=0.0,
            quartiles=(0.0, 0.0, 0.0),
            outliers=[], confidence_interval=(0.0, 0.0)
        )
        
    def _create_empty_trend(self) -> TrendAnalysis:
        """Create empty trend analysis."""
        return TrendAnalysis(
            trend_direction="stable",
            trend_strength=0.0,
            trend_significance=False,
            predicted_next_value=None
        )
        
    def _create_empty_prediction(self) -> PerformancePrediction:
        """Create empty performance prediction."""
        return PerformancePrediction(
            predicted_execution_time=0.0,
            predicted_memory_usage=0,
            predicted_nodes_visited=0,
            confidence_level=0.0,
            prediction_interval=(0.0, 0.0)
        )
