#!/usr/bin/env python3
"""
Test script for hello_auto.py
Demonstrates automated testing concepts
"""

import subprocess
import sys

def run_test(description, command, expected_in_output=None):
    """
    Run a test case
    Args:
        description (str): Test description
        command (list): Command to execute
        expected_in_output (str): Text that should appear in output
    """
    print(f"\nTesting: {description}")
    print(f"Command: {' '.join(command)}")
    print("-" * 40)
    
    try:
        result = subprocess.run(command, capture_output=True, text=True)
        print("Output:")
        print(result.stdout)
        
        if expected_in_output and expected_in_output in result.stdout:
            print("✓ Test PASSED")
        elif expected_in_output:
            print("✗ Test FAILED - Expected text not found")
        else:
            print("✓ Test completed")
            
    except Exception as e:
        print(f"✗ Test FAILED with error: {e}")

def main():
    """Run all test cases"""
    print("Automated Testing for hello_auto.py")
    print("=" * 50)
    
    # Test cases
    test_cases = [
        ("No arguments", ["python3", "hello_auto.py"], "Default Message"),
        ("Single argument", ["python3", "hello_auto.py", "Test"], "Custom Message: Test"),
        ("Multiple arguments", ["python3", "hello_auto.py", "Hello", "World"], "Custom Message: Hello World"),
        ("Direct execution", ["./hello_auto.py", "Direct test"], "Custom Message: Direct test")
    ]
    
    for description, command, expected in test_cases:
        run_test(description, command, expected)
    
    print("\n" + "=" * 50)
    print("All tests completed!")

if __name__ == "__main__":
    main()
