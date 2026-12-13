# Lab 5: Automating Linux Process Management

## Objectives

By the end of this lab, students will be able to:

- Create Python scripts to automate Linux process monitoring and management
- Use Python's **subprocess** and **os** modules to interact with system processes
- Filter and search for specific processes using command-line tools
- Implement process termination functionality with proper error handling
- Monitor CPU and memory usage of processes in real-time
- Write automated logs for process monitoring data
- Handle exceptions and errors when working with system processes

## Prerequisites

Before starting this lab, students should have:

- Basic knowledge of Linux command-line operations
- Understanding of fundamental Python programming concepts (variables, functions, loops)
- Familiarity with Linux processes and the **ps** command
- Basic understanding of file operations in Python
- Knowledge of what Process IDs (PIDs) are and how they work

## Lab Environment Setup

**Ready-to-Use Cloud Machines**: Al Nafi provides Linux-based cloud machines for this lab. Simply click **Start Lab** to access your pre-configured environment. No need to build your own virtual machine or install additional software.

Your cloud machine comes with:

- Python 3.x pre-installed
- All necessary system utilities
- Text editor (nano/vim)
- Full root access for process management

## Task 1: Create Basic Process Filtering Script

### Subtask 1.1: Create the Initial Script Structure

First, let's create our main Python script that will handle process management automation.

1. Open your terminal in the cloud machine
2. Create a new Python file:

```bash
nano proc_auto.py

```

3. Add the basic script structure:

```python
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

```

4. Save the file (Ctrl+X, then Y, then Enter)
5. Make the script executable:

```bash
chmod +x proc_auto.py

```

### Subtask 1.2: Test the Basic Filtering Functionality

1. Run the script to test basic functionality:

```bash
python3 proc_auto.py

```

2. You should see output showing Python processes currently running on your system.
3. Let's create a simple test process to make our demonstrations more interesting:

```bash
# In another terminal, start a simple background process
sleep 300 &

```

4. Now test filtering for the sleep process:

```python
# Add this test to your script temporarily
test_process = "sleep"
print(f"\nSearching for processes containing '{test_process}':")
processes = filter_processes_by_name(test_process)
display_processes(processes)

```

## Task 2: Add Process Termination Functionality

### Subtask 2.1: Implement Process Killing by PID

Now let's extend our script to include the ability to terminate processes by their Process ID (PID).

1. Open the script again:

```bash
nano proc_auto.py

```

2. Add the following functions after the existing code:

```python
def get_pid_from_process_line(process_line):
    """
    Extract PID from a ps command output line
    """
    try:
        # PID is typically the second column in ps -aux output
        parts = process_line.split()
        if len(parts) >= 2:
            return int(parts[1])
        return None
    except (ValueError, IndexError):
        return None

def kill_process_by_pid(pid, signal_type=signal.SIGTERM):
    """
    Kill a process by PID using os.kill()
    """
    try:
        # Check if process exists first
        os.kill(pid, 0)  # Signal 0 checks if process exists
        
        # Attempt to kill the process
        os.kill(pid, signal_type)
        print(f"Successfully sent signal {signal_type} to process {pid}")
        return True
        
    except ProcessLookupError:
        print(f"Error: Process with PID {pid} does not exist")
        return False
    except PermissionError:
        print(f"Error: Permission denied to kill process {pid}")
        return False
    except Exception as e:
        print(f"Error killing process {pid}: {e}")
        return False

def kill_process_by_name(process_name, force=False):
    """
    Kill processes by name (kills all matching processes)
    """
    processes = filter_processes_by_name(process_name)
    killed_count = 0
    
    if len(processes) <= 1:  # Only header or no processes
        print(f"No processes found with name containing '{process_name}'")
        return 0
    
    signal_type = signal.SIGKILL if force else signal.SIGTERM
    signal_name = "SIGKILL" if force else "SIGTERM"
    
    print(f"\nAttempting to kill processes containing '{process_name}' using {signal_name}:")
    
    for process_line in processes[1:]:  # Skip header
        pid = get_pid_from_process_line(process_line)
        if pid:
            print(f"Attempting to kill PID {pid}: {process_line.split()[-1]}")
            if kill_process_by_pid(pid, signal_type):
                killed_count += 1
    
    print(f"\nSuccessfully killed {killed_count} processes")
    return killed_count

def interactive_process_killer():
    """
    Interactive menu for killing processes
    """
    while True:
        print("\n" + "=" * 50)
        print("Process Killer Menu")
        print("=" * 50)
        print("1. Kill process by PID")
        print("2. Kill processes by name (SIGTERM)")
        print("3. Force kill processes by name (SIGKILL)")
        print("4. List processes by name")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == '1':
            try:
                pid = int(input("Enter PID to kill: "))
                kill_process_by_pid(pid)
            except ValueError:
                print("Invalid PID. Please enter a number.")
        
        elif choice == '2':
            process_name = input("Enter process name to kill: ").strip()
            if process_name:
                kill_process_by_name(process_name, force=False)
        
        elif choice == '3':
            process_name = input("Enter process name to force kill: ").strip()
            if process_name:
                confirm = input(f"Are you sure you want to FORCE KILL all processes containing '{process_name}'? (yes/no): ")
                if confirm.lower() == 'yes':
                    kill_process_by_name(process_name, force=True)
        
        elif choice == '4':
            process_name = input("Enter process name to search: ").strip()
            if process_name:
                processes = filter_processes_by_name(process_name)
                display_processes(processes)
        
        elif choice == '5':
            print("Exiting process killer...")
            break
        
        else:
            print("Invalid choice. Please enter 1-5.")

```

### Subtask 2.2: Test Process Termination

1. First, create some test processes:

```bash
# Create a few test processes
sleep 600 &
sleep 700 &
sleep 800 &

```

2. Update the main section of your script:

```python
# Update the main section
if __name__ == "__main__":
    print("Process Management Automation Script")
    print("=" * 40)
    
    # Start interactive menu
    interactive_process_killer()

```

3. Run the script and test the killing functionality:

```bash
python3 proc_auto.py

```

4. Try different options:
   - List sleep processes (option 4)
   - Kill one by PID (option 1)
   - Kill remaining by name (option 2)

## Task 3: Implement Process Monitoring with Logging

### Subtask 3.1: Create Process Monitoring Functions

Now let's add continuous monitoring functionality that tracks CPU and memory usage.

1. Add these monitoring functions to your script:

```python
def get_process_info(pid):
    """
    Get detailed process information including CPU and memory usage
    """
    try:
        # Use ps to get specific process information
        result = subprocess.run(['ps', '-p', str(pid), '-o', 'pid,ppid,%cpu,%mem,vsz,rss,comm'], 
                              capture_output=True, 
                              text=True, 
                              check=True)
        
        lines = result.stdout.strip().split('\n')
        if len(lines) >= 2:
            return lines[1]  # Return the data line (skip header)
        return None
        
    except subprocess.CalledProcessError:
        return None

def parse_process_info(process_info_line):
    """
    Parse process information line into a dictionary
    """
    if not process_info_line:
        return None
    
    parts = process_info_line.split()
    if len(parts) >= 7:
        return {
            'pid': parts[0],
            'ppid': parts[1],
            'cpu_percent': parts[2],
            'mem_percent': parts[3],
            'vsz': parts[4],  # Virtual memory size
            'rss': parts[5],  # Resident set size (physical memory)
            'command': parts[6]
        }
    return None

def log_process_info(pid, log_file="process_monitor.log"):
    """
    Log process information to a file
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    process_info = get_process_info(pid)
    
    if process_info:
        parsed_info = parse_process_info(process_info)
        if parsed_info:
            log_entry = (f"{timestamp} | PID: {parsed_info['pid']} | "
                        f"CPU: {parsed_info['cpu_percent']}% | "
                        f"MEM: {parsed_info['mem_percent']}% | "
                        f"VSZ: {parsed_info['vsz']}KB | "
                        f"RSS: {parsed_info['rss']}KB | "
                        f"CMD: {parsed_info['command']}\n")
            
            try:
                with open(log_file, 'a') as f:
                    f.write(log_entry)
                return True
            except IOError as e:
                print(f"Error writing to log file: {e}")
                return False
    
    # Log error if process not found
    error_entry = f"{timestamp} | ERROR: Process {pid} not found or inaccessible\n"
    try:
        with open(log_file, 'a') as f:
            f.write(error_entry)
    except IOError as e:
        print(f"Error writing to log file: {e}")
    
    return False

def monitor_process(pid, duration=60, interval=5, log_file="process_monitor.log"):
    """
    Monitor a process for a specified duration, logging every interval seconds
    """
    print(f"Starting monitoring for PID {pid}")
    print(f"Duration: {duration} seconds, Interval: {interval} seconds")
    print(f"Log file: {log_file}")
    print("Press Ctrl+C to stop monitoring early\n")
    
    # Initialize log file with header
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    header = f"\n{'='*80}\nProcess Monitoring Started: {timestamp}\nPID: {pid}\n{'='*80}\n"
    
    try:
        with open(log_file, 'a') as f:
            f.write(header)
    except IOError as e:
        print(f"Error initializing log file: {e}")
        return
    
    start_time = time.time()
    iteration = 0
    
    try:
        while time.time() - start_time < duration:
            iteration += 1
            print(f"Monitoring iteration {iteration}...")
            
            # Log current process information
            if log_process_info(pid, log_file):
                # Also display current info to console
                process_info = get_process_info(pid)
                if process_info:
                    parsed_info = parse_process_info(process_info)
                    if parsed_info:
                        print(f"  CPU: {parsed_info['cpu_percent']}% | "
                              f"MEM: {parsed_info['mem_percent']}% | "
                              f"RSS: {parsed_info['rss']}KB")
                    else:
                        print("  Could not parse process information")
                else:
                    print(f"  Process {pid} no longer exists")
                    break
            else:
                print(f"  Failed to log information for PID {pid}")
                break
            
            # Wait for next interval
            time.sleep(interval)
    
    except KeyboardInterrupt:
        print("\nMonitoring stopped by user")
    
    # Write footer to log
    end_timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    footer = f"{'='*80}\nProcess Monitoring Ended: {end_timestamp}\n{'='*80}\n\n"
    
    try:
        with open(log_file, 'a') as f:
            f.write(footer)
    except IOError as e:
        print(f"Error writing footer to log file: {e}")
    
    print(f"\nMonitoring completed. Check {log_file} for detailed logs.")

```

### Subtask 3.2: Add Monitoring Menu Options

1. Update the interactive menu to include monitoring options:

```python
def interactive_process_manager():
    """
    Enhanced interactive menu with monitoring capabilities
    """
    while True:
        print("\n" + "=" * 60)
        print("Advanced Process Management System")
        print("=" * 60)
        print("1. Kill process by PID")
        print("2. Kill processes by name (SIGTERM)")
        print("3. Force kill processes by name (SIGKILL)")
        print("4. List processes by name")
        print("5. Monitor process by PID")
        print("6. View current process info")
        print("7. View monitoring log")
        print("8. Exit")
        
        choice = input("\nEnter your choice (1-8): ").strip()
        
        if choice == '1':
            try:
                pid = int(input("Enter PID to kill: "))
                kill_process_by_pid(pid)
            except ValueError:
                print("Invalid PID. Please enter a number.")
        
        elif choice == '2':
            process_name = input("Enter process name to kill: ").strip()
            if process_name:
                kill_process_by_name(process_name, force=False)
        
        elif choice == '3':
            process_name = input("Enter process name to force kill: ").strip()
            if process_name:
                confirm = input(f"Are you sure you want to FORCE KILL all processes containing '{process_name}'? (yes/no): ")
                if confirm.lower() == 'yes':
                    kill_process_by_name(process_name, force=True)
        
        elif choice == '4':
            process_name = input("Enter process name to search: ").strip()
            if process_name:
                processes = filter_processes_by_name(process_name)
                display_processes(processes)
        
        elif choice == '5':
            try:
                pid = int(input("Enter PID to monitor: "))
                duration = int(input("Enter monitoring duration in seconds (default 60): ") or "60")
                interval = int(input("Enter monitoring interval in seconds (default 5): ") or "5")
                log_file = input("Enter log file name (default: process_monitor.log): ").strip() or "process_monitor.log"
                
                monitor_process(pid, duration, interval, log_file)
                
            except ValueError:
                print("Invalid input. Please enter valid numbers.")
        
        elif choice == '6':
            try:
                pid = int(input("Enter PID to check: "))
                process_info = get_process_info(pid)
                if process_info:
                    parsed_info = parse_process_info(process_info)
                    if parsed_info:
                        print(f"\nProcess Information for PID {pid}:")
                        print("-" * 40)
                        print(f"Parent PID: {parsed_info['ppid']}")
                        print(f"CPU Usage: {parsed_info['cpu_percent']}%")
                        print(f"Memory Usage: {parsed_info['mem_percent']}%")
                        print(f"Virtual Memory: {parsed_info['vsz']} KB")
                        print(f"Physical Memory: {parsed_info['rss']} KB")
                        print(f"Command: {parsed_info['command']}")
                    else:
                        print("Could not parse process information")
                else:
                    print(f"Process {pid} not found")
            except ValueError:
                print("Invalid PID. Please enter a number.")
        
        elif choice == '7':
            log_file = input("Enter log file name to view (default: process_monitor.log): ").strip() or "process_monitor.log"
            try:
                with open(log_file, 'r') as f:
                    content = f.read()
                    if content:
                        print(f"\nContents of {log_file}:")
                        print("-" * 80)
                        print(content)
                        print("-" * 80)
                    else:
                        print(f"Log file {log_file} is empty")
            except FileNotFoundError:
                print(f"Log file {log_file} not found")
            except IOError as e:
                print(f"Error reading log file: {e}")
        
        elif choice == '8':
            print("Exiting process management system...")
            break
        
        else:
            print("Invalid choice. Please enter 1-8.")

```

### Subtask 3.3: Test Process Monitoring

1. Create a test process that will use some CPU:

```bash
# Create a CPU-intensive process for testing
yes > /dev/null &
echo $!  # This will show the PID

```

2. Update the main section of your script:

```python
# Update the main section
if __name__ == "__main__":
    print("Advanced Process Management Automation Script")
    print("=" * 50)
    
    # Start interactive menu
    interactive_process_manager()

```

3. Run the script and test monitoring:

```bash
python3 proc_auto.py

```

4. Test the monitoring functionality:
   - Use option 5 to monitor the CPU-intensive process
   - Set a short duration (30 seconds) and 5-second intervals
   - Watch the real-time output and check the log file afterward

## Task 4: Implement Comprehensive Error Handling

### Subtask 4.1: Add Robust Error Handling

Let's enhance our script with comprehensive error handling for all edge cases.

1. Add these enhanced error handling functions:

```python
def validate_pid(pid_input):
    """
    Validate PID input and return integer PID or None
    """
    try:
        pid = int(pid_input)
        if pid <= 0:
            print("Error: PID must be a positive integer")
            return None
        return pid
    except ValueError:
        print("Error: PID must be a valid integer")
        return None

def check_process_exists(pid):
    """
    Check if a process exists without sending any signal
    """
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        # Process exists but we don't have permission to signal it
        return True
    except Exception:
        return False

def safe_kill_process(pid, signal_type=signal.SIGTERM, timeout=5):
    """
    Safely kill a process with timeout and verification
    """
    if not check_process_exists(pid):
        print(f"Error: Process {pid} does not exist")
        return False
    
    try:
        # Send the kill signal
        os.kill(pid, signal_type)
        signal_name = "SIGKILL" if signal_type == signal.SIGKILL else "SIGTERM"
        print(f"Sent {signal_name} to process {pid}")
        
        # Wait and verify the process is gone
        start_time = time.time()
        while time.time() - start_time < timeout:
            if not check_process_exists(pid):
                print(f"Process {pid} successfully terminated")
                return True
            time.sleep(0.1)
        
        # If we get here, process is still running
        if signal_type != signal.SIGKILL:
            print(f"Process {pid} did not respond to SIGTERM, trying SIGKILL...")
            return safe_kill_process(pid, signal.SIGKILL, timeout)
        else:
            print(f"Warning: Process {pid} may still be running after SIGKILL")
            return False
            
    except PermissionError:
        print(f"Error: Permission denied to kill process {pid}")
        print("Try running the script with sudo for system processes")
        return False
    except Exception as e:
        print(f"Unexpected error killing process {pid}: {e}")
        return False

def safe_monitor_process(pid, duration=60, interval=5, log_file="process_monitor.log"):
    """
    Safely monitor a process with comprehensive error handling
    """
    # Validate inputs
    if not validate_pid(pid):
        return False
    
    if duration <= 0:
        print("Error: Duration must be positive")
        return False
    
    if interval <= 0:
        print("Error: Interval must be positive")
        return False
    
    if interval > duration:
        print("Warning: Interval is longer than duration, adjusting...")
        interval = duration
    
    # Check if process exists before starting
    if not check_process_exists(pid):
        print(f"Error: Process {pid} does not exist")
        return False
    
    # Test log file write permissions
    try:
        with open(log_file, 'a') as f:
            f.write("")  # Test write
    except IOError as e:
        print(f"Error: Cannot write to log file {log_file}: {e}")
        return False
    
    print(f"Starting safe monitoring for PID {pid}")
    print(f"Duration: {duration} seconds, Interval: {interval} seconds")
    print(f"Log file: {log_file}")
    print("Press Ctrl+C to stop monitoring early\n")
    
    # Initialize log file with header
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    header = f"\n{'='*80}\nSafe Process Monitoring Started: {timestamp}\nPID: {pid}\nDuration: {duration}s, Interval: {interval}s\n{'='*80}\n"
    
    try:
        with open(log_file, 'a') as f:
            f.write(header)
    except IOError as e:
        print(f"Error writing header to log file: {e}")
        return False
    
    start_time = time.time()
    iteration = 0
    consecutive_failures = 0
    max_failures = 3
    
    try:
        while time.time() - start_time < duration:
            iteration += 1
            current_time = time.time() - start_time
            print(f"Monitoring iteration {iteration} (elapsed: {current_time:.1f}s)...")
            
            # Check if process still exists
            if not check_process_exists(pid):
                print(f"Process {pid} no longer exists. Stopping monitoring.")
                break
            
            # Log current process information
            success = log_process_info(pid, log_file)
            
            if success:
                consecutive_failures = 0
                # Display current info to console
                process_info = get_process_info(pid)
                if process_info:
                    parsed_info = parse_process_info(process_info)
                    if parsed_info:
                        print(f"  CPU: {parsed_info['cpu_percent']}% | "
                              f"MEM: {parsed_info['mem_percent']}% | "
                              f"RSS: {parsed_info['rss']}KB | "
                              f"CMD: {parsed_info['command']}")
                    else:
                        print("  Warning: Could not parse process information")
                        consecutive_failures += 1
                else:
                    print(f"  Warning: Could not get process information for PID {pid}")
                    consecutive_failures += 1
            else:
                consecutive_failures += 1
                print(f"  Failed to log information for PID {pid} (failure {consecutive_failures}/{max_failures})")
            
            # Stop if too many consecutive failures
            if consecutive_failures >= max_failures:
                print(f"Too many consecutive failures ({max_failures}). Stopping monitoring.")
                break
            
            # Wait for next interval
            remaining_time = duration - (time.time() - start_time)
            sleep_time = min(interval, remaining_time)
            
            if sleep_time > 0:
                time.sleep(sleep_time)
    
    except KeyboardInterrupt:
        print("\nMonitoring stopped by user")
    except Exception as e:
        print(f"Unexpected error during monitoring: {e}")
    
    # Write footer to log
    end_timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    total_time = time.time() - start_time
    footer = f"{'='*80}\nSafe Process Monitoring Ended: {end_timestamp}\nTotal monitoring time: {total_time:.1f} seconds\nIterations completed: {iteration}\n{'='*80}\n\n"
    
    try:
        with open(log_file, 'a') as f:
            f.write(footer)
    except IOError as e:
        print(f"Error writing footer to log file: {e}")
    
    print(f"\nMonitoring completed. Total time: {total_time:.1f} seconds")
    print(f"Check {log_file} for detailed logs.")
    return True

```

### Subtask 4.2: Create the Final Complete Script

Now let's put everything together in a complete, production-ready script:

```python
#!/usr/bin/env python3
"""
Advanced Process Management Automation Script
Lab 5: Automating Linux Process Management

This script provides comprehensive process management capabilities including:
- Process filtering and searching
- Safe process termination
- Real-time process monitoring with logging
- Comprehensive error handling
"""

import subprocess
import os
import sys
import time
import signal
from datetime import datetime

class ProcessManager:
    """
    A comprehensive process management class
    """
    
    def __init__(self):
        self.default_log_file = "process_monitor.log"
    
    def run_ps_command(self):
        """Execute ps -aux command and return the output"""
        try:
            result = subprocess.run(['ps', '-aux'], 
                                  capture_output=True, 
                                  text=True, 
                                  check=True)
            return result.stdout
        except subprocess.CalledProcessError as e:
            print(f"Error running ps command: {e}")
            return None
        except Exception as e:
            print(f"Unexpected error running ps command: {e}")
            return None
    
    def filter_processes_by_name(self, process_name):
        """Filter processes by name from ps -aux output"""
        if not process_name or not process_name.strip():
            print("Error: Process name cannot be empty")
            return []
        
        ps_output = self.run_ps_command()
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
    
    def display_processes(self, processes):
        """Display the filtered processes in a readable format"""
        if not processes:
            print("No processes found.")
            return
        
        print(f"\nFound {len(processes)-1} matching processes:")
        print("-" * 100)
        for process in processes:
            print(process)
        print("-" * 100)
    
    def validate_pid(self, pid_input):
        """Validate PID input and return integer PID or None"""
        try:
            pid = int(pid_input)
            if pid <= 0:
                print("Error: PID must be a positive integer")
                return None
            return pid
        except ValueError:
            print("Error: PID must be a valid integer")
            return None
    
    def check_process_exists(self, pid):
        """Check if a process exists"""
        try:
            os.kill(pid, 0)
            return True
        except ProcessLookupError:
            return False
        except PermissionError:
            return True  # Process exists but we don't have permission
        except Exception:
            return False
    
    def safe_kill_process(self, pid, signal_type=signal.SIGTERM, timeout=5):
        """Safely kill a process with timeout and verification"""
        if not self.check_process_exists(pid):
            print(f"Error: Process {pid} does not exist")
            return False
        
        try:
            os.kill(pid, signal_type)
            signal_name = "SIGKILL" if signal_type == signal.SIGKILL else "SIGTERM"
            print(f"Sent {signal_name} to process {pid}")
            
            # Wait and verify the process is gone
            start_time = time.time()
            while time.time() - start_time < timeout:
                if not self.check_process_exists(pid):
                    print(f"Process {pid} successfully terminated")
                    return True
                time.sleep(0.1)
            
            # If process is still running and we used SIGTERM, try SIGKILL
            if signal_type != signal.SIGKILL:
                print(f"Process {pid} did not respond to SIGTERM, trying SIGKILL...")
                return self.
```