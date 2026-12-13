# Lab 3: Automating System Commands with Python

## Objectives

By the end of this lab, students will be able to:

- Understand how to use Python's **subprocess** module to execute Linux commands
- Capture and process command output programmatically
- Implement proper error handling for system command execution
- Create automated scripts that log system information
- Accept and process command-line arguments in Python scripts
- Build practical automation tools for system administration tasks

## Prerequisites

Before starting this lab, students should have:

- Basic knowledge of Python programming (variables, functions, file operations)
- Familiarity with common Linux commands (ls, pwd, whoami)
- Understanding of file input/output operations
- Basic command-line navigation skills

## Ready-to-Use Cloud Machines

Al Nafi provides Linux-based cloud machines for this lab. Simply click **Start Lab** to access your pre-configured environment. No need to build your own virtual machine or install additional software - everything is ready to use.

## Lab Environment Setup

Your cloud machine comes with:

- Python 3.x pre-installed
- Standard Linux command-line tools
- Text editor (nano/vim)
- All necessary permissions for file operations

## Task 1: Creating the Basic System Automation Script

### Subtask 1.1: Create the Initial Script File

First, let's create our main script file and set up the basic structure.

1. Open a terminal in your cloud machine
2. Create a new Python script file:

```bash
nano sys_auto.py

```

3. Start with the basic script structure:

```python
#!/usr/bin/env python3
"""
System Automation Script
This script runs Linux commands and captures their output
"""

import subprocess
import sys
import datetime

def main():
    print("System Automation Script Started")
    print("=" * 40)

if __name__ == "__main__":
    main()

```

4. Save the file by pressing **Ctrl + X**, then **Y**, then **Enter**
5. Make the script executable:

```bash
chmod +x sys_auto.py

```

### Subtask 1.2: Test the Basic Script

Run your script to ensure it works:

```bash
python3 sys_auto.py

```

You should see the startup message displayed.

## Task 2: Implementing Subprocess Module for Linux Commands

### Subtask 2.1: Add the Subprocess Functionality

Now let's modify our script to run Linux commands using the **subprocess** module.

1. Open the script for editing:

```bash
nano sys_auto.py

```

2. Replace the content with this enhanced version:

```python
#!/usr/bin/env python3
"""
System Automation Script
This script runs Linux commands and captures their output
"""

import subprocess
import sys
import datetime

def run_command(command):
    """
    Execute a Linux command and return the result
    """
    try:
        # Run the command and capture output
        result = subprocess.run(
            command.split(),
            capture_output=True,
            text=True,
            check=True
        )
        return True, result.stdout.strip()
    except subprocess.CalledProcessError as e:
        return False, f"Command failed: {e}"
    except FileNotFoundError:
        return False, f"Command not found: {command}"

def main():
    print("System Automation Script Started")
    print("=" * 40)
    
    # List of commands to run
    commands = ["ls", "pwd", "whoami"]
    
    for cmd in commands:
        print(f"\nRunning command: {cmd}")
        success, output = run_command(cmd)
        
        if success:
            print(f"Output: {output}")
        else:
            print(f"Error: {output}")

if __name__ == "__main__":
    main()

```

3. Save the file and test it:

```bash
python3 sys_auto.py

```

### Subtask 2.2: Understanding the Subprocess Module

The **subprocess.run()** function is the recommended way to run system commands in Python. Key parameters:

- **command.split()**: Splits the command string into a list
- **capture_output=True**: Captures both stdout and stderr
- **text=True**: Returns output as strings instead of bytes
- **check=True**: Raises an exception if the command fails

## Task 3: Implementing Output Logging

### Subtask 3.1: Add Logging Functionality

Let's enhance our script to save all output to a log file.

1. Update the script with logging capabilities:

```python
#!/usr/bin/env python3
"""
System Automation Script
This script runs Linux commands and captures their output
"""

import subprocess
import sys
import datetime

def run_command(command):
    """
    Execute a Linux command and return the result
    """
    try:
        result = subprocess.run(
            command.split(),
            capture_output=True,
            text=True,
            check=True
        )
        return True, result.stdout.strip()
    except subprocess.CalledProcessError as e:
        return False, f"Command failed: {e}"
    except FileNotFoundError:
        return False, f"Command not found: {command}"

def log_output(message, log_file="sys_output.log"):
    """
    Write output to log file with timestamp
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_file, "a") as f:
        f.write(f"[{timestamp}] {message}\n")

def main():
    print("System Automation Script Started")
    print("=" * 40)
    
    # Clear previous log file
    with open("sys_output.log", "w") as f:
        f.write("System Command Automation Log\n")
        f.write("=" * 50 + "\n")
    
    # List of commands to run
    commands = ["ls", "pwd", "whoami"]
    
    for cmd in commands:
        print(f"\nRunning command: {cmd}")
        success, output = run_command(cmd)
        
        if success:
            print(f"Output: {output}")
            log_output(f"SUCCESS - {cmd}: {output}")
        else:
            print(f"Error: {output}")
            log_output(f"ERROR - {cmd}: {output}")

if __name__ == "__main__":
    main()

```

2. Run the script and check the log file:

```bash
python3 sys_auto.py
cat sys_output.log

```

### Subtask 3.2: Verify Log File Contents

The log file should contain timestamped entries for each command execution. Example output:

```
System Command Automation Log
==================================================
[2024-01-15 10:30:15] SUCCESS - ls: file1.txt file2.txt sys_auto.py
[2024-01-15 10:30:15] SUCCESS - pwd: /home/student
[2024-01-15 10:30:15] SUCCESS - whoami: student

```

## Task 4: Adding Error Handling for Invalid Commands

### Subtask 4.1: Test Error Handling

Let's add some invalid commands to test our error handling:

1. Modify the commands list in the script:

```python
# List of commands to run (including invalid ones for testing)
commands = ["ls", "pwd", "whoami", "invalidcommand", "ls /nonexistent"]

```

2. Run the script to see error handling in action:

```bash
python3 sys_auto.py

```

### Subtask 4.2: Enhanced Error Handling

Let's improve our error handling with more specific error types:

```python
#!/usr/bin/env python3
"""
System Automation Script
This script runs Linux commands and captures their output
"""

import subprocess
import sys
import datetime

def run_command(command):
    """
    Execute a Linux command and return the result with detailed error handling
    """
    try:
        result = subprocess.run(
            command.split(),
            capture_output=True,
            text=True,
            check=True
        )
        return True, result.stdout.strip()
    except subprocess.CalledProcessError as e:
        # Command executed but returned non-zero exit code
        error_msg = f"Command failed with exit code {e.returncode}"
        if e.stderr:
            error_msg += f": {e.stderr.strip()}"
        return False, error_msg
    except FileNotFoundError:
        # Command not found in system PATH
        return False, f"Command not found: {command.split()[0]}"
    except Exception as e:
        # Any other unexpected error
        return False, f"Unexpected error: {str(e)}"

def log_output(message, log_file="sys_output.log"):
    """
    Write output to log file with timestamp
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_file, "a") as f:
        f.write(f"[{timestamp}] {message}\n")

def main():
    print("System Automation Script Started")
    print("=" * 40)
    
    # Initialize log file
    with open("sys_output.log", "w") as f:
        f.write("System Command Automation Log\n")
        f.write("=" * 50 + "\n")
    
    # List of commands to run (including some that might fail)
    commands = ["ls", "pwd", "whoami", "date", "ls /nonexistent"]
    
    success_count = 0
    error_count = 0
    
    for cmd in commands:
        print(f"\nRunning command: {cmd}")
        success, output = run_command(cmd)
        
        if success:
            print(f"✓ Output: {output}")
            log_output(f"SUCCESS - {cmd}: {output}")
            success_count += 1
        else:
            print(f"✗ Error: {output}")
            log_output(f"ERROR - {cmd}: {output}")
            error_count += 1
    
    # Summary
    print(f"\n" + "=" * 40)
    print(f"Execution Summary:")
    print(f"Successful commands: {success_count}")
    print(f"Failed commands: {error_count}")
    log_output(f"SUMMARY - Success: {success_count}, Errors: {error_count}")

if __name__ == "__main__":
    main()

```

3. Test the enhanced error handling:

```bash
python3 sys_auto.py

```

## Task 5: Adding Command-Line Argument Support

### Subtask 5.1: Implement Command-Line Argument Processing

Now let's extend the script to accept commands as command-line arguments:

```python
#!/usr/bin/env python3
"""
System Automation Script
This script runs Linux commands and captures their output
Usage: python3 sys_auto.py [command1] [command2] ...
"""

import subprocess
import sys
import datetime

def run_command(command):
    """
    Execute a Linux command and return the result with detailed error handling
    """
    try:
        result = subprocess.run(
            command.split(),
            capture_output=True,
            text=True,
            check=True
        )
        return True, result.stdout.strip()
    except subprocess.CalledProcessError as e:
        error_msg = f"Command failed with exit code {e.returncode}"
        if e.stderr:
            error_msg += f": {e.stderr.strip()}"
        return False, error_msg
    except FileNotFoundError:
        return False, f"Command not found: {command.split()[0]}"
    except Exception as e:
        return False, f"Unexpected error: {str(e)}"

def log_output(message, log_file="sys_output.log"):
    """
    Write output to log file with timestamp
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_file, "a") as f:
        f.write(f"[{timestamp}] {message}\n")

def show_usage():
    """
    Display usage information
    """
    print("Usage: python3 sys_auto.py [command1] [command2] ...")
    print("Examples:")
    print("  python3 sys_auto.py ls")
    print("  python3 sys_auto.py ls pwd whoami")
    print("  python3 sys_auto.py 'ls -la' date")

def main():
    print("System Automation Script Started")
    print("=" * 40)
    
    # Initialize log file
    with open("sys_output.log", "w") as f:
        f.write("System Command Automation Log\n")
        f.write("=" * 50 + "\n")
    
    # Check for command-line arguments
    if len(sys.argv) > 1:
        # Use commands from command line
        commands = sys.argv[1:]
        print(f"Running {len(commands)} command(s) from command line:")
    else:
        # Use default commands
        commands = ["ls", "pwd", "whoami", "date"]
        print("No commands specified. Running default commands:")
    
    success_count = 0
    error_count = 0
    
    for cmd in commands:
        print(f"\nRunning command: {cmd}")
        success, output = run_command(cmd)
        
        if success:
            print(f"✓ Output: {output}")
            log_output(f"SUCCESS - {cmd}: {output}")
            success_count += 1
        else:
            print(f"✗ Error: {output}")
            log_output(f"ERROR - {cmd}: {output}")
            error_count += 1
    
    # Summary
    print(f"\n" + "=" * 40)
    print(f"Execution Summary:")
    print(f"Successful commands: {success_count}")
    print(f"Failed commands: {error_count}")
    print(f"Log saved to: sys_output.log")
    log_output(f"SUMMARY - Success: {success_count}, Errors: {error_count}")

if __name__ == "__main__":
    main()

```

### Subtask 5.2: Test Command-Line Arguments

Test the script with different command-line arguments:

1. Run with default commands:

```bash
python3 sys_auto.py

```

2. Run with specific commands:

```bash
python3 sys_auto.py ls pwd

```

3. Run with complex commands:

```bash
python3 sys_auto.py "ls -la" "ps aux" whoami

```

4. Test with invalid commands:

```bash
python3 sys_auto.py invalidcommand ls

```

## Task 6: Final Script Enhancement and Testing

### Subtask 6.1: Add Help Option and Final Polish

Let's add a help option and final improvements:

```python
#!/usr/bin/env python3
"""
System Automation Script
This script runs Linux commands and captures their output
Usage: python3 sys_auto.py [options] [command1] [command2] ...
"""

import subprocess
import sys
import datetime
import os

def run_command(command):
    """
    Execute a Linux command and return the result with detailed error handling
    """
    try:
        result = subprocess.run(
            command.split(),
            capture_output=True,
            text=True,
            check=True
        )
        return True, result.stdout.strip()
    except subprocess.CalledProcessError as e:
        error_msg = f"Command failed with exit code {e.returncode}"
        if e.stderr:
            error_msg += f": {e.stderr.strip()}"
        return False, error_msg
    except FileNotFoundError:
        return False, f"Command not found: {command.split()[0]}"
    except Exception as e:
        return False, f"Unexpected error: {str(e)}"

def log_output(message, log_file="sys_output.log"):
    """
    Write output to log file with timestamp
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        with open(log_file, "a") as f:
            f.write(f"[{timestamp}] {message}\n")
    except IOError as e:
        print(f"Warning: Could not write to log file: {e}")

def show_usage():
    """
    Display usage information
    """
    print("\nSystem Automation Script")
    print("=" * 30)
    print("Usage: python3 sys_auto.py [options] [command1] [command2] ...")
    print("\nOptions:")
    print("  -h, --help    Show this help message")
    print("\nExamples:")
    print("  python3 sys_auto.py")
    print("  python3 sys_auto.py ls")
    print("  python3 sys_auto.py ls pwd whoami")
    print("  python3 sys_auto.py 'ls -la' date 'df -h'")
    print("\nDefault commands: ls, pwd, whoami, date")

def main():
    # Check for help option
    if len(sys.argv) > 1 and sys.argv[1] in ['-h', '--help']:
        show_usage()
        return
    
    print("System Automation Script Started")
    print("=" * 40)
    
    # Initialize log file
    log_file = "sys_output.log"
    try:
        with open(log_file, "w") as f:
            f.write("System Command Automation Log\n")
            f.write("=" * 50 + "\n")
        print(f"Log file initialized: {log_file}")
    except IOError as e:
        print(f"Warning: Could not initialize log file: {e}")
    
    # Determine commands to run
    if len(sys.argv) > 1:
        commands = sys.argv[1:]
        print(f"Running {len(commands)} command(s) from command line:")
    else:
        commands = ["ls", "pwd", "whoami", "date"]
        print("No commands specified. Running default commands:")
    
    # Display commands to be executed
    for i, cmd in enumerate(commands, 1):
        print(f"  {i}. {cmd}")
    
    success_count = 0
    error_count = 0
    
    print("\nExecution Results:")
    print("-" * 20)
    
    for cmd in commands:
        print(f"\n[{cmd}]")
        success, output = run_command(cmd)
        
        if success:
            print(f"✓ {output}")
            log_output(f"SUCCESS - {cmd}: {output}")
            success_count += 1
        else:
            print(f"✗ {output}")
            log_output(f"ERROR - {cmd}: {output}")
            error_count += 1
    
    # Final summary
    print(f"\n" + "=" * 40)
    print(f"Execution Summary:")
    print(f"✓ Successful commands: {success_count}")
    print(f"✗ Failed commands: {error_count}")
    print(f"📄 Log file: {log_file}")
    
    if os.path.exists(log_file):
        file_size = os.path.getsize(log_file)
        print(f"📊 Log file size: {file_size} bytes")
    
    log_output(f"SUMMARY - Success: {success_count}, Errors: {error_count}")

if __name__ == "__main__":
    main()

```

### Subtask 6.2: Comprehensive Testing

Test all functionality:

1. Test help option:

```bash
python3 sys_auto.py --help

```

2. Test default behavior:

```bash
python3 sys_auto.py

```

3. Test with custom commands:

```bash
python3 sys_auto.py "ls -la" "df -h" "free -m"

```

4. Check the log file:

```bash
cat sys_output.log

```

5. Test error handling:

```bash
python3 sys_auto.py badcommand "ls /nonexistent"

```

## Troubleshooting Common Issues

### Issue 1: Permission Denied

If you get permission errors:

```bash
chmod +x sys_auto.py

```

### Issue 2: Python Not Found

If python3 is not found, try:

```bash
python sys_auto.py

```

### Issue 3: Module Import Errors

The subprocess module is part of Python's standard library. If you get import errors, ensure you're using Python 3.x:

```bash
python3 --version

```

### Issue 4: Log File Not Created

Check write permissions in the current directory:

```bash
ls -la
touch test_file
rm test_file

```

## Verification Steps

1. **Script Creation**: Verify sys_auto.py exists and is executable
2. **Basic Functionality**: Script runs without errors
3. **Command Execution**: Linux commands execute successfully
4. **Log File Creation**: sys_output.log is created and contains timestamped entries
5. **Error Handling**: Invalid commands are handled gracefully
6. **Command-Line Arguments**: Script accepts and processes arguments correctly

## Conclusion

In this lab, you have successfully created a comprehensive system automation script that demonstrates several important concepts:

**Key Accomplishments:**

- **Subprocess Module Mastery**: You learned how to use Python's subprocess module to execute Linux commands programmatically, which is essential for system automation tasks.
- **Error Handling Implementation**: You implemented robust error handling that gracefully manages command failures, missing commands, and unexpected errors.
- **Logging System**: You created a logging mechanism that captures all command outputs with timestamps, providing an audit trail for automated operations.
- **Command-Line Interface**: You built a flexible script that can accept commands as arguments, making it reusable for different automation scenarios.
- **Real-World Application**: This script serves as a foundation for more complex automation tasks like system monitoring, backup operations, and administrative workflows.

**Why This Matters:**

System automation is crucial in modern IT environments. The skills you've developed here enable you to:

- Automate repetitive administrative tasks
- Create monitoring and reporting tools
- Build deployment and maintenance scripts
- Integrate Python applications with system operations

This lab provides a solid foundation for advanced automation projects and demonstrates how Python can serve as a powerful tool for system administration and DevOps practices.