#!/usr/bin/env python3
"""
Launch script for Professional Path Optimization application.

This script provides an easy way to launch the application with proper
configuration and error handling.
"""

import sys
import os
import subprocess
import logging
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

def check_dependencies():
    """Check if all required dependencies are installed."""
    required_packages = [
        'streamlit',
        'networkx',
        'matplotlib',
        'plotly',
        'pandas',
        'numpy',
        'psutil'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("❌ Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\n📦 Install missing packages with:")
        print("   pip install -r requirements.txt")
        return False
    
    return True

def check_python_version():
    """Check if Python version is compatible."""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"   Current version: {sys.version}")
        return False
    return True

def setup_logging():
    """Set up logging configuration."""
    log_dir = Path("logs")
    log_dir.mkdir(exist_ok=True)
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s [%(levelname)s] %(name)s: %(message)s',
        handlers=[
            logging.FileHandler(log_dir / "app.log"),
            logging.StreamHandler()
        ]
    )

def launch_application():
    """Launch the Streamlit application."""
    try:
        print("🚀 Launching Professional Path Optimization...")
        print("=" * 50)
       
        if not check_python_version():
            return False
        
       
        if not check_dependencies():
            return False
        
    
        setup_logging()
     
        print("✅ All checks passed!")
        print("🌐 Starting web application...")
        print("📱 Open your browser to the URL shown below")
        print("=" * 50)
        
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "app.py",
            "--server.port", "8501",
            "--server.address", "localhost",
            "--browser.gatherUsageStats", "false"
        ])
        
        return True
        
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
        return True
    except Exception as e:
        print(f"❌ Error launching application: {e}")
        return False

def show_help():
    """Show help information."""
    print("Professional Path Optimization - Launch Script")
    print("=" * 50)
    print("Usage: python launch.py [options]")
    print("\nOptions:")
    print("  --help, -h     Show this help message")
    print("  --test, -t     Run tests instead of launching app")
    print("  --install, -i  Install dependencies")
    print("\nExamples:")
    print("  python launch.py              # Launch the application")
    print("  python launch.py --test       # Run test suite")
    print("  python launch.py --install    # Install dependencies")

def run_tests():
    """Run the test suite."""
    try:
        print("🧪 Running test suite...")
        print("=" * 30)
        
        result = subprocess.run([
            sys.executable, "run_tests.py"
        ], capture_output=True, text=True)
        
        print(result.stdout)
        if result.stderr:
            print("Errors:")
            print(result.stderr)
        
        return result.returncode == 0
        
    except Exception as e:
        print(f"❌ Error running tests: {e}")
        return False

def install_dependencies():
    """Install required dependencies."""
    try:
        print("📦 Installing dependencies...")
        print("=" * 30)
        
        result = subprocess.run([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ])
        
        if result.returncode == 0:
            print("✅ Dependencies installed successfully!")
            return True
        else:
            print("❌ Failed to install dependencies")
            return False
            
    except Exception as e:
        print(f"❌ Error installing dependencies: {e}")
        return False

def main():
    """Main function."""
    if len(sys.argv) > 1:
        arg = sys.argv[1].lower()
        
        if arg in ['--help', '-h']:
            show_help()
            return True
        elif arg in ['--test', '-t']:
            return run_tests()
        elif arg in ['--install', '-i']:
            return install_dependencies()
        else:
            print(f"❌ Unknown option: {arg}")
            show_help()
            return False
    else:
        return launch_application()

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
