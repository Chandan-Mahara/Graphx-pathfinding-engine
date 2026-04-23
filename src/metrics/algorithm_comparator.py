

from typing import List, Dict, Optional, Any, Tuple
from dataclasses import dataclass
import statistics
import logging

logger = logging.getLogger(__name__)


@dataclass
class ComparisonResult:
    """Result of algorithm comparison analysis."""
    algorithm_name: str
    execution_time: float
    memory_usage: int
    nodes_visited: int
    path_cost: Optional[float]
    success: bool
    efficiency_score: float
    suitability_score: float
    overall_rank: int


@dataclass
class ComparisonSummary:
    """Summary of algorithm comparison results."""
    best_overall: str
    fastest: str
    most_memory_efficient: str
    most_accurate: str
    most_suitable_for_graph: str
    detailed_results: List[ComparisonResult]
    recommendations: List[str]


class AlgorithmComparator:
    
    
    def __init__(self):
        """Initialize the algorithm comparator."""
        self.comparison_history = []
        
    def compare_algorithms(self, results: List[Dict[str, Any]], 
                          graph_info: Dict[str, Any]) -> ComparisonSummary:
        """
        Compare multiple algorithm results.
        
        Args:
            results: List of algorithm results
            graph_info: Information about the graph being analyzed
            
        Returns:
            ComparisonSummary with detailed comparison results
        """
        if not results:
            return self._create_empty_summary()
            
        # Calculate detailed results for each algorithm
        detailed_results = []
        for result in results:
            comparison_result = self._analyze_algorithm_result(result, graph_info)
            detailed_results.append(comparison_result)
            
        # Sort by overall rank
        detailed_results.sort(key=lambda x: x.overall_rank)
        
        # Generate summary
        summary = self._generate_summary(detailed_results, graph_info)
        summary.detailed_results = detailed_results
        
        # Store in history
        self.comparison_history.append(summary)
        
        return summary
        
    def _analyze_algorithm_result(self, result: Dict[str, Any], 
                                 graph_info: Dict[str, Any]) -> ComparisonResult:
        """Analyze a single algorithm result."""
        # Calculate efficiency score
        efficiency_score = self._calculate_efficiency_score(result, graph_info)
        
        # Calculate suitability score
        suitability_score = self._calculate_suitability_score(result, graph_info)
        
        # Calculate overall rank
        overall_rank = self._calculate_overall_rank(result, efficiency_score, suitability_score)
        
        return ComparisonResult(
            algorithm_name=result['algorithm_name'],
            execution_time=result['execution_time'],
            memory_usage=result['memory_usage'],
            nodes_visited=result['nodes_visited'],
            path_cost=result['total_cost'],
            success=result['success'],
            efficiency_score=efficiency_score,
            suitability_score=suitability_score,
            overall_rank=overall_rank
        )
        
    def _calculate_efficiency_score(self, result: Dict[str, Any], 
                                   graph_info: Dict[str, Any]) -> float:
        """Calculate efficiency score for an algorithm result."""
        score = 0.0
        
        # Time efficiency (inverse of execution time)
        if result['execution_time'] > 0:
            score += 1.0 / result['execution_time']
            
        # Memory efficiency (inverse of memory usage)
        if result['memory_usage'] > 0:
            score += 1.0 / result['memory_usage']
            
        # Node efficiency (fewer nodes visited is better)
        if result['nodes_visited'] > 0:
            score += 1.0 / result['nodes_visited']
            
        # Success bonus
        if result['success']:
            score += 10.0
            
        # Path quality bonus
        if result['success'] and result['total_cost'] is not None:
            # Lower cost is better
            score += 1.0 / result['total_cost']
            
        return score
        
    def _calculate_suitability_score(self, result: Dict[str, Any], 
                                    graph_info: Dict[str, Any]) -> float:
        """Calculate suitability score based on graph characteristics."""
        score = 0.0
        algorithm_name = result['algorithm_name'].lower()
        
        # Graph size suitability
        graph_size = graph_info.get('num_nodes', 0)
        if graph_size < 100:
            # Small graphs - BFS/DFS might be suitable
            if 'bfs' in algorithm_name or 'dfs' in algorithm_name:
                score += 5.0
        elif graph_size < 1000:
            # Medium graphs - Dijkstra/A* are good
            if 'dijkstra' in algorithm_name or 'astar' in algorithm_name:
                score += 5.0
        else:
            # Large graphs - need efficient algorithms
            if 'dijkstra' in algorithm_name or 'astar' in algorithm_name:
                score += 5.0
                
        # Graph density suitability
        density = graph_info.get('density', 0)
        if density > 0.5:
            # Dense graphs - Floyd-Warshall might be suitable
            if 'floyd' in algorithm_name:
                score += 3.0
        else:
            # Sparse graphs - Dijkstra/A* are better
            if 'dijkstra' in algorithm_name or 'astar' in algorithm_name:
                score += 3.0
                
        # Negative weights suitability
        has_negative_weights = graph_info.get('has_negative_weights', False)
        if has_negative_weights:
            # Only Bellman-Ford can handle negative weights
            if 'bellman' in algorithm_name:
                score += 10.0
            else:
                score -= 5.0  # Penalty for unsuitable algorithms
                
        # Directed graph suitability
        is_directed = graph_info.get('is_directed', True)
        if not is_directed and 'bellman' in algorithm_name:
            score -= 3.0  # Bellman-Ford requires directed graphs
            
        return score
        
    def _calculate_overall_rank(self, result: Dict[str, Any], 
                               efficiency_score: float, suitability_score: float) -> int:
        """Calculate overall rank for an algorithm."""
        # Weighted combination of efficiency and suitability
        overall_score = 0.6 * efficiency_score + 0.4 * suitability_score
        
        # Convert to rank (lower is better)
        return int(1000 - overall_score * 10)
        
    def _generate_summary(self, detailed_results: List[ComparisonResult], 
                         graph_info: Dict[str, Any]) -> ComparisonSummary:
        """Generate comparison summary."""
        if not detailed_results:
            return self._create_empty_summary()
            
        # Find best in each category
        best_overall = detailed_results[0].algorithm_name
        fastest = min(detailed_results, key=lambda x: x.execution_time).algorithm_name
        most_memory_efficient = min(detailed_results, key=lambda x: x.memory_usage).algorithm_name
        
        # Most accurate (successful with lowest cost)
        successful_results = [r for r in detailed_results if r.success and r.path_cost is not None]
        if successful_results:
            most_accurate = min(successful_results, key=lambda x: x.path_cost).algorithm_name
        else:
            most_accurate = "None"
            
        # Most suitable for this graph
        most_suitable_for_graph = max(detailed_results, key=lambda x: x.suitability_score).algorithm_name
        
        # Generate recommendations
        recommendations = self._generate_recommendations(detailed_results, graph_info)
        
        return ComparisonSummary(
            best_overall=best_overall,
            fastest=fastest,
            most_memory_efficient=most_memory_efficient,
            most_accurate=most_accurate,
            most_suitable_for_graph=most_suitable_for_graph,
            detailed_results=detailed_results,
            recommendations=recommendations
        )
        
    def _generate_recommendations(self, detailed_results: List[ComparisonResult], 
                                 graph_info: Dict[str, Any]) -> List[str]:
        """Generate recommendations based on comparison results."""
        recommendations = []
        
        # Graph size recommendations
        graph_size = graph_info.get('num_nodes', 0)
        if graph_size < 50:
            recommendations.append("For small graphs, BFS or DFS may be sufficient and faster.")
        elif graph_size > 1000:
            recommendations.append("For large graphs, consider using A* with a good heuristic for better performance.")
            
        # Density recommendations
        density = graph_info.get('density', 0)
        if density > 0.7:
            recommendations.append("Dense graphs may benefit from Floyd-Warshall for all-pairs shortest path.")
            
        # Negative weights recommendations
        if graph_info.get('has_negative_weights', False):
            recommendations.append("Graph has negative weights - only Bellman-Ford can handle this correctly.")
            
        # Performance recommendations
        fastest_result = min(detailed_results, key=lambda x: x.execution_time)
        if fastest_result.execution_time < 0.001:
            recommendations.append(f"{fastest_result.algorithm_name} is very fast for this graph size.")
            
        # Memory recommendations
        most_memory_efficient = min(detailed_results, key=lambda x: x.memory_usage)
        if most_memory_efficient.memory_usage < 1000000:  # Less than 1MB
            recommendations.append(f"{most_memory_efficient.algorithm_name} uses minimal memory.")
            
        # Accuracy recommendations
        successful_results = [r for r in detailed_results if r.success]
        if len(successful_results) < len(detailed_results):
            failed_algorithms = [r.algorithm_name for r in detailed_results if not r.success]
            recommendations.append(f"Some algorithms failed: {', '.join(failed_algorithms)}")
            
        return recommendations
        
    def _create_empty_summary(self) -> ComparisonSummary:
        """Create empty summary when no results are available."""
        return ComparisonSummary(
            best_overall="None",
            fastest="None",
            most_memory_efficient="None",
            most_accurate="None",
            most_suitable_for_graph="None",
            detailed_results=[],
            recommendations=["No algorithms to compare."]
        )
        
    def get_algorithm_recommendations(self, graph_info: Dict[str, Any]) -> List[str]:
        """
        Get algorithm recommendations based on graph characteristics.
        
        Args:
            graph_info: Information about the graph
            
        Returns:
            List of recommendations
        """
        recommendations = []
        
        graph_size = graph_info.get('num_nodes', 0)
        density = graph_info.get('density', 0)
        has_negative_weights = graph_info.get('has_negative_weights', False)
        is_directed = graph_info.get('is_directed', True)
        
        # Size-based recommendations
        if graph_size < 50:
            recommendations.append("BFS or DFS: Good for small graphs and unweighted shortest path.")
        elif graph_size < 500:
            recommendations.append("Dijkstra: Excellent for medium-sized graphs with non-negative weights.")
            recommendations.append("A*: Great for medium graphs when you have a good heuristic.")
        else:
            recommendations.append("A*: Best for large graphs with a good heuristic function.")
            recommendations.append("Dijkstra: Reliable for large graphs but may be slower than A*.")
            
        # Weight-based recommendations
        if has_negative_weights:
            recommendations.append("Bellman-Ford: Only algorithm that can handle negative weights.")
        else:
            recommendations.append("Dijkstra or A*: More efficient than Bellman-Ford for non-negative weights.")
            
        # Density-based recommendations
        if density > 0.5:
            recommendations.append("Floyd-Warshall: Consider for dense graphs if you need all-pairs shortest path.")
            
        # Direction-based recommendations
        if not is_directed:
            recommendations.append("BFS/DFS: Good for undirected graphs.")
            recommendations.append("Avoid Bellman-Ford: Requires directed graphs.")
            
        return recommendations
        
    def export_comparison(self, summary: ComparisonSummary, filepath: str) -> None:
        """
        Export comparison results to file.
        
        Args:
            summary: ComparisonSummary to export
            filepath: Path to save the comparison
        """
        import json
        
        # Convert to serializable format
        data = {
            'best_overall': summary.best_overall,
            'fastest': summary.fastest,
            'most_memory_efficient': summary.most_memory_efficient,
            'most_accurate': summary.most_accurate,
            'most_suitable_for_graph': summary.most_suitable_for_graph,
            'detailed_results': [
                {
                    'algorithm_name': r.algorithm_name,
                    'execution_time': r.execution_time,
                    'memory_usage': r.memory_usage,
                    'nodes_visited': r.nodes_visited,
                    'path_cost': r.path_cost,
                    'success': r.success,
                    'efficiency_score': r.efficiency_score,
                    'suitability_score': r.suitability_score,
                    'overall_rank': r.overall_rank
                }
                for r in summary.detailed_results
            ],
            'recommendations': summary.recommendations
        }
        
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
            
        logger.info(f"Exported comparison results to {filepath}")
        
    def get_comparison_history(self) -> List[ComparisonSummary]:
        """Get history of all comparisons performed."""
        return self.comparison_history.copy()
