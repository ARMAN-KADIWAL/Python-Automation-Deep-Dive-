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
