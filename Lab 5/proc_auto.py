#!/usr/bin/env python3
"""
Process Automation Script
Lab 5: Automating Linux Process Management
"""

import subprocess
import os
import sys
import time
import signal
from datetime import datetime

def run_ps_command():
    """
    Execute ps -aux command and return the output
    """
    try:
        result = subprocess.run(['ps', '-aux'], 
                              capture_output=True, 
                              text=True, 
                              check=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"Error running ps command: {e}")
        return None

def filter_processes_by_name(process_name):
    """
    Filter processes by name from ps -aux output
    """
    ps_output = run_ps_command()
    if ps_output is None:
        return []
    
    filtered_processes = []
    lines = ps_output.strip().split('\n')
    
    # Keep the header line
    if lines:
        filtered_processes.append(lines[0])
    
    # Filter processes containing the specified name
    for line in lines[1:]:
        if process_name.lower() in line.lower():
            filtered_processes.append(line)
    
    return filtered_processes

def display_processes(processes):
    """
    Display the filtered processes in a readable format
    """
    if not processes:
        print("No processes found.")
        return
    
    print("\nFiltered Processes:")
    print("-" * 80)
    for process in processes:
        print(process)
    print("-" * 80)

# Test the basic functionality
if __name__ == "__main__":
    print("Process Management Automation Script")
    print("=" * 40)
    
    # Test with a common process name
    test_process = "python"
    print(f"\nSearching for processes containing '{test_process}':")
    processes = filter_processes_by_name(test_process)
    display_processes(processes)
