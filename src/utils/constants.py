"""
Constants and configuration values.

This module contains constants used throughout the application.
"""

# Algorithm names
ALGORITHM_NAMES = {
    'bfs': 'Breadth-First Search',
    'dfs': 'Depth-First Search', 
    'dijkstra': "Dijkstra's Algorithm",
    'astar': 'A* Algorithm',
    'bellman_ford': 'Bellman-Ford Algorithm',
    'floyd_warshall': 'Floyd-Warshall Algorithm'
}

# Default graph settings
DEFAULT_GRAPH_SETTINGS = {
    'num_nodes': 10,
    'num_edges': 15,
    'weight_range': (1.0, 10.0),
    'directed': True,
    'connected': True
}

# Visualization settings
VISUALIZATION_SETTINGS = {
    'default_width': 800,
    'default_height': 600,
    'node_size': 20,
    'edge_width': 2,
    'path_edge_width': 4,
    'colors': {
        'node_default': 'lightblue',
        'node_visited': 'lightgreen',
        'node_current': 'red',
        'node_source': 'green',
        'node_target': 'purple',
        'edge_default': 'lightgray',
        'edge_path': 'red',
        'edge_highlighted': 'orange'
    }
}

# Performance thresholds
PERFORMANCE_THRESHOLDS = {
    'fast_execution_time': 0.001,  # 1ms
    'slow_execution_time': 1.0,    # 1s
    'low_memory_usage': 1000000,   # 1MB
    'high_memory_usage': 100000000, # 100MB
    'efficient_node_ratio': 0.1,   # 10% of nodes visited
    'inefficient_node_ratio': 0.8   # 80% of nodes visited
}

# File formats
SUPPORTED_FILE_FORMATS = {
    'graph_import': ['.json', '.csv'],
    'graph_export': ['.json', '.csv'],
    'results_export': ['.csv', '.json', '.xlsx']
}

# Error messages
ERROR_MESSAGES = {
    'no_graph': 'No graph data available. Please create or load a graph.',
    'no_algorithms': 'No algorithms selected. Please select at least one algorithm.',
    'graph_validation_failed': 'Graph validation failed. Please check your graph structure.',
    'algorithm_execution_failed': 'Algorithm execution failed. Please check the error message.',
    'file_import_failed': 'File import failed. Please check the file format and content.',
    'file_export_failed': 'File export failed. Please check the file permissions.'
}

# Success messages
SUCCESS_MESSAGES = {
    'graph_created': 'Graph created successfully.',
    'graph_imported': 'Graph imported successfully.',
    'graph_exported': 'Graph exported successfully.',
    'algorithms_executed': 'Algorithms executed successfully.',
    'results_exported': 'Results exported successfully.'
}
