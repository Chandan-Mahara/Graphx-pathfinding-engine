"""
Configuration file for Professional Path Optimization application.

This file contains configuration settings and constants used throughout the application.
"""

import os
from pathlib import Path

APP_NAME = "Professional Path Optimization"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = "Advanced graph algorithms with real-time visualization and performance analysis"

BASE_DIR = Path(__file__).parent
SRC_DIR = BASE_DIR / "src"
TESTS_DIR = BASE_DIR / "tests"
DOCS_DIR = BASE_DIR / "docs"
DATA_DIR = BASE_DIR / "data"

for directory in [DATA_DIR]:
    directory.mkdir(exist_ok=True)


LOGGING_CONFIG = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'standard': {
            'format': '%(asctime)s [%(levelname)s] %(name)s: %(message)s'
        },
        'detailed': {
            'format': '%(asctime)s [%(levelname)s] %(name)s:%(lineno)d: %(message)s'
        }
    },
    'handlers': {
        'default': {
            'level': 'INFO',
            'formatter': 'standard',
            'class': 'logging.StreamHandler',
        },
        'file': {
            'level': 'DEBUG',
            'formatter': 'detailed',
            'class': 'logging.FileHandler',
            'filename': BASE_DIR / 'logs' / 'app.log',
            'mode': 'a',
        }
    },
    'loggers': {
        '': {
            'handlers': ['default', 'file'],
            'level': 'DEBUG',
            'propagate': False
        }
    }
}

STREAMLIT_CONFIG = {
    'theme': {
        'primaryColor': '#667eea',
        'backgroundColor': '#ffffff',
        'secondaryBackgroundColor': '#f0f2f6',
        'textColor': '#262730'
    },
    'server': {
        'port': 8501,
        'enableCORS': False,
        'enableXsrfProtection': False
    }
}

# Graph generation defaults
DEFAULT_GRAPH_SETTINGS = {
    'random': {
        'num_nodes': 10,
        'num_edges': 15,
        'weight_range': (1.0, 10.0),
        'directed': True,
        'connected': True
    },
    'grid': {
        'rows': 5,
        'cols': 5,
        'weight_range': (1.0, 10.0),
        'diagonal_edges': False
    },
    'complete': {
        'num_nodes': 5,
        'weight_range': (1.0, 10.0),
        'directed': False
    },
    'tree': {
        'num_nodes': 10,
        'branching_factor': 2,
        'weight_range': (1.0, 10.0)
    }
}

# Visualization settings
VISUALIZATION_CONFIG = {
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
    },
    'layouts': ['spring', 'circular', 'hierarchical']
}

PERFORMANCE_THRESHOLDS = {
    'fast_execution_time': 0.001,  # 1ms
    'slow_execution_time': 1.0,    # 1s
    'low_memory_usage': 1000000,   # 1MB
    'high_memory_usage': 100000000, # 100MB
    'efficient_node_ratio': 0.1,   # 10% of nodes visited
    'inefficient_node_ratio': 0.8   # 80% of nodes visited
}


ALGORITHM_CONFIG = {
    'default_algorithms': ['Dijkstra', 'A*'],
    'step_by_step_delay': 0.5,  # seconds
    'max_steps_display': 1000,
    'performance_tracking': True
}

# File format settings
FILE_FORMATS = {
    'supported_import': ['.json', '.csv'],
    'supported_export': ['.json', '.csv', '.xlsx'],
    'max_file_size': 10 * 1024 * 1024,  # 10MB
    'encoding': 'utf-8'
}

# Error messages
ERROR_MESSAGES = {
    'no_graph': 'No graph data available. Please create or load a graph.',
    'no_algorithms': 'No algorithms selected. Please select at least one algorithm.',
    'graph_validation_failed': 'Graph validation failed. Please check your graph structure.',
    'algorithm_execution_failed': 'Algorithm execution failed. Please check the error message.',
    'file_import_failed': 'File import failed. Please check the file format and content.',
    'file_export_failed': 'File export failed. Please check the file permissions.',
    'invalid_node_name': 'Invalid node name. Use alphanumeric characters, underscores, or hyphens.',
    'invalid_edge_weight': 'Invalid edge weight. Must be a positive number.',
    'negative_weights_not_supported': 'This algorithm does not support negative edge weights.',
    'graph_not_connected': 'Graph is not connected. Some nodes may be unreachable.',
    'no_path_found': 'No path found between source and target nodes.'
}

SUCCESS_MESSAGES = {
    'graph_created': 'Graph created successfully.',
    'graph_imported': 'Graph imported successfully.',
    'graph_exported': 'Graph exported successfully.',
    'algorithms_executed': 'Algorithms executed successfully.',
    'results_exported': 'Results exported successfully.',
    'node_added': 'Node added successfully.',
    'edge_added': 'Edge added successfully.',
    'source_target_set': 'Source and target nodes set successfully.'
}

DEBUG = os.getenv('DEBUG', 'False').lower() == 'true'
TESTING = os.getenv('TESTING', 'False').lower() == 'true'

PERFORMANCE_MONITORING = {
    'enabled': True,
    'sample_rate': 0.1,  # 10% of operations
    'max_history': 1000,
    'alert_thresholds': {
        'execution_time': 5.0,  # 5 seconds
        'memory_usage': 500 * 1024 * 1024,  # 500MB
        'error_rate': 0.1  # 10%
    }
}

# Cache settings
CACHE_CONFIG = {
    'enabled': True,
    'max_size': 100,
    'ttl': 3600,  # 1 hour
    'backend': 'memory'  # or 'redis' for production
}

# Security settings
SECURITY_CONFIG = {
    'max_file_upload_size': 10 * 1024 * 1024,  # 10MB
    'allowed_file_types': ['.json', '.csv'],
    'sanitize_inputs': True,
    'rate_limiting': {
        'enabled': True,
        'requests_per_minute': 60
    }
}

# Export settings
EXPORT_CONFIG = {
    'default_format': 'csv',
    'include_metadata': True,
    'compress_large_files': True,
    'max_rows_per_file': 10000
}

# UI settings
UI_CONFIG = {
    'theme': 'light',  # or 'dark'
    'sidebar_state': 'expanded',
    'page_title': APP_NAME,
    'page_icon': '🗺️',
    'layout': 'wide',
    'initial_sidebar_state': 'expanded'
}

# Algorithm-specific settings
ALGORITHM_SPECIFIC_CONFIG = {
    'astar': {
        'default_heuristic': 'euclidean',
        'heuristic_weight': 1.0,
        'allow_diagonal': True
    },
    'dijkstra': {
        'priority_queue_type': 'heap',
        'early_termination': True
    },
    'bellman_ford': {
        'max_iterations': None,  # None for automatic
        'detect_negative_cycles': True
    },
    'floyd_warshall': {
        'optimize_memory': True,
        'parallel_processing': False
    }
}

# Validation settings
VALIDATION_CONFIG = {
    'strict_mode': False,
    'validate_on_creation': True,
    'validate_before_execution': True,
    'max_graph_size': 10000,  # nodes
    'max_edges': 100000
}

# Sample data
SAMPLE_GRAPHS = {
    'simple_path': {
        'nodes': ['A', 'B', 'C', 'D', 'E'],
        'edges': [('A', 'B', 1), ('B', 'C', 2), ('C', 'D', 1), ('D', 'E', 3)],
        'source': 'A',
        'target': 'E',
        'description': 'Simple linear path'
    },
    'grid_3x3': {
        'nodes': [f'({i},{j})' for i in range(3) for j in range(3)],
        'edges': [
            ('(0,0)', '(0,1)', 1), ('(0,1)', '(0,2)', 1),
            ('(0,0)', '(1,0)', 1), ('(1,0)', '(2,0)', 1),
            ('(1,0)', '(1,1)', 1), ('(1,1)', '(1,2)', 1),
            ('(0,1)', '(1,1)', 1), ('(1,1)', '(2,1)', 1),
            ('(0,2)', '(1,2)', 1), ('(1,2)', '(2,2)', 1),
            ('(2,0)', '(2,1)', 1), ('(2,1)', '(2,2)', 1)
        ],
        'source': '(0,0)',
        'target': '(2,2)',
        'description': '3x3 grid graph'
    }
}

def get_config():
    """Get the complete configuration dictionary."""
    return {
        'app': {
            'name': APP_NAME,
            'version': APP_VERSION,
            'description': APP_DESCRIPTION
        },
        'paths': {
            'base_dir': str(BASE_DIR),
            'src_dir': str(SRC_DIR),
            'tests_dir': str(TESTS_DIR),
            'docs_dir': str(DOCS_DIR),
            'data_dir': str(DATA_DIR)
        },
        'logging': LOGGING_CONFIG,
        'streamlit': STREAMLIT_CONFIG,
        'graph': DEFAULT_GRAPH_SETTINGS,
        'visualization': VISUALIZATION_CONFIG,
        'performance': PERFORMANCE_THRESHOLDS,
        'algorithms': ALGORITHM_CONFIG,
        'files': FILE_FORMATS,
        'errors': ERROR_MESSAGES,
        'success': SUCCESS_MESSAGES,
        'development': {
            'debug': DEBUG,
            'testing': TESTING
        },
        'monitoring': PERFORMANCE_MONITORING,
        'cache': CACHE_CONFIG,
        'security': SECURITY_CONFIG,
        'export': EXPORT_CONFIG,
        'ui': UI_CONFIG,
        'algorithm_specific': ALGORITHM_SPECIFIC_CONFIG,
        'validation': VALIDATION_CONFIG,
        'samples': SAMPLE_GRAPHS
    }
