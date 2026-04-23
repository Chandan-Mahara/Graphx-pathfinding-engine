

import sys
import os
import subprocess
import pytest

def run_tests():
    """Run all unit tests."""
    print("🧪 Running Professional Path Optimization Tests")
    print("=" * 50)
 
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
    
    test_args = [
        'tests/',
        '-v',  # verbose output
        '--tb=short',  # short traceback format
        '--color=yes',  # colored output
        '--durations=10'  # show 10 slowest tests
    ]
    
    try:
        result = pytest.main(test_args)
        
        if result == 0:
            print("\n✅ All tests passed!")
        else:
            print(f"\n❌ {result} test(s) failed!")
            
        return result == 0
        
    except Exception as e:
        print(f"\n💥 Error running tests: {e}")
        return False

def run_specific_test(test_file):
    """Run a specific test file."""
    print(f"🧪 Running {test_file}")
    print("=" * 30)
    
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
    
    test_args = [
        test_file,
        '-v',
        '--tb=short',
        '--color=yes'
    ]
    
    try:
        result = pytest.main(test_args)
        return result == 0
    except Exception as e:
        print(f"💥 Error running test: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) > 1:
      
        test_file = sys.argv[1]
        if not test_file.startswith('tests/'):
            test_file = f'tests/{test_file}'
        success = run_specific_test(test_file)
    else:
     
        success = run_tests()
    
    sys.exit(0 if success else 1)
