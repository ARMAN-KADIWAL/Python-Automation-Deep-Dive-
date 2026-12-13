# Lab 1: Getting Started with Python for Automation

## Objectives

By the end of this lab, you will be able to:

- Verify Python installation on a Linux system
- Create and execute basic Python scripts
- Understand Python script structure and syntax
- Implement command-line argument handling in Python scripts
- Test Python automation scripts with different input parameters
- Apply fundamental Python concepts for automation tasks

## Prerequisites

Before starting this lab, you should have:

- Basic understanding of command-line interface (CLI)
- Familiarity with text editors (nano, vim, or gedit)
- Basic knowledge of file system navigation in Linux
- Understanding of what automation means in computing context

**Note**: Al Nafi provides ready-to-use Linux-based cloud machines for this lab. Simply click **Start Lab** to access your pre-configured environment. No need to build your own virtual machine or install additional software.

## Lab Environment

This lab runs entirely on a single Linux machine provided by Al Nafi. All tasks, code execution, and testing will be performed on this same machine. The environment includes:

- Ubuntu Linux operating system
- Python 3.x pre-installed
- Text editors (nano, vim, gedit)
- Terminal access
- All necessary permissions for file creation and execution

## Task 1: Verify Python Installation

### Subtask 1.1: Check Python Version

First, we need to confirm that Python is properly installed on your lab machine.

1. Open the terminal by pressing **Ctrl + Alt + T** or clicking on the terminal icon
2. Execute the following command to check the Python version:

```bash
python3 --version

```

3. You should see output similar to:

```
Python 3.8.10

```

**Note**: The exact version number may vary, but it should be Python 3.6 or higher for modern automation tasks.

### Subtask 1.2: Verify Python Interactive Mode

1. Test Python's interactive mode by running:

```bash
python3

```

2. You should see the Python prompt:

```
Python 3.8.10 (default, Nov 14 2022, 12:59:47)
[GCC 9.4.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>>

```

3. Exit the interactive mode by typing:

```python
exit()

```

### Subtask 1.3: Check Python Path

1. Verify where Python is installed:

```bash
which python3

```

2. Expected output:

```
/usr/bin/python3

```

This confirms Python is properly installed and accessible from the command line.

## Task 2: Create Your First Automation Script

### Subtask 2.1: Create the Script File

1. Create a new directory for your Python automation scripts:

```bash
mkdir ~/python_automation
cd ~/python_automation

```

2. Create a new Python file using nano text editor:

```bash
nano hello_auto.py

```

### Subtask 2.2: Write the Basic Script

1. In the nano editor, type the following code:

```python
#!/usr/bin/env python3
"""
Basic Python Automation Script
This script demonstrates fundamental Python automation concepts
"""

def main():
    """Main function that prints automation message"""
    print("Automation with Python!")
    print("Welcome to your first automation script!")
    print("Python makes automation tasks simple and powerful.")

if __name__ == "__main__":
    main()

```

2. Save the file by pressing **Ctrl + X**, then **Y**, then **Enter**

### Subtask 2.3: Make the Script Executable

1. Make your script executable:

```bash
chmod +x hello_auto.py

```

2. Verify the file permissions:

```bash
ls -l hello_auto.py

```

Expected output:

```
-rwxrwxr-x 1 student student 234 Nov 15 10:30 hello_auto.py

```

### Subtask 2.4: Run the Basic Script

1. Execute your script using Python:

```bash
python3 hello_auto.py

```

2. Expected output:

```
Automation with Python!
Welcome to your first automation script!
Python makes automation tasks simple and powerful.

```

3. You can also run it directly (since we made it executable):

```bash
./hello_auto.py

```

## Task 3: Extend Script with Command-Line Arguments

### Subtask 3.1: Understanding Command-Line Arguments

Command-line arguments allow users to pass information to scripts when running them. This makes scripts more flexible and reusable for different scenarios.

### Subtask 3.2: Modify the Script

1. Open the script for editing:

```bash
nano hello_auto.py

```

2. Replace the entire content with this enhanced version:

```python
#!/usr/bin/env python3
"""
Enhanced Python Automation Script with Command-Line Arguments
This script accepts user input and creates custom automation messages
"""

import sys

def print_custom_message(custom_text):
    """
    Function to print custom automation message
    Args:
        custom_text (str): Custom message from user
    """
    print("=" * 50)
    print("PYTHON AUTOMATION SCRIPT")
    print("=" * 50)
    print(f"Custom Message: {custom_text}")
    print("Powered by Python automation!")
    print("=" * 50)

def print_default_message():
    """Function to print default message when no arguments provided"""
    print("=" * 50)
    print("PYTHON AUTOMATION SCRIPT")
    print("=" * 50)
    print("Default Message: Automation with Python!")
    print("Tip: Try running with a custom message!")
    print("Example: python3 hello_auto.py 'Your custom message here'")
    print("=" * 50)

def main():
    """Main function that handles command-line arguments"""
    # Check if command-line arguments were provided
    if len(sys.argv) > 1:
        # Join all arguments after the script name into one message
        custom_message = " ".join(sys.argv[1:])
        print_custom_message(custom_message)
    else:
        print_default_message()
    
    # Display additional information
    print(f"Script executed with {len(sys.argv)} total arguments")
    print(f"Script name: {sys.argv[0]}")

if __name__ == "__main__":
    main()

```

3. Save the file (**Ctrl + X**, **Y**, **Enter**)

### Subtask 3.3: Understanding the Enhanced Code

Key components of the enhanced script:

- **import sys**: Provides access to command-line arguments
- **sys.argv**: List containing command-line arguments
- **sys.argv[0]**: Always contains the script name
- **sys.argv[1:]**: Contains user-provided arguments
- **len(sys.argv)**: Total number of arguments including script name

## Task 4: Test the Script with Different Arguments

### Subtask 4.1: Test Without Arguments

1. Run the script without any arguments:

```bash
python3 hello_auto.py

```

2. Expected output:

```
==================================================
PYTHON AUTOMATION SCRIPT
==================================================
Default Message: Automation with Python!
Tip: Try running with a custom message!
Example: python3 hello_auto.py 'Your custom message here'
==================================================
Script executed with 1 total arguments
Script name: hello_auto.py

```

### Subtask 4.2: Test with Single Argument

1. Run the script with one argument:

```bash
python3 hello_auto.py "Hello World"

```

2. Expected output:

```
==================================================
PYTHON AUTOMATION SCRIPT
==================================================
Custom Message: Hello World
Powered by Python automation!
==================================================
Script executed with 2 total arguments
Script name: hello_auto.py

```

### Subtask 4.3: Test with Multiple Arguments

1. Run the script with multiple arguments:

```bash
python3 hello_auto.py "Automating" "tasks" "with" "Python" "is" "awesome"

```

2. Expected output:

```
==================================================
PYTHON AUTOMATION SCRIPT
==================================================
Custom Message: Automating tasks with Python is awesome
Powered by Python automation!
==================================================
Script executed with 7 total arguments
Script name: hello_auto.py

```

### Subtask 4.4: Test with Special Characters

1. Test with special characters and numbers:

```bash
python3 hello_auto.py "Processing 100 files in /home/user directory!"

```

2. Expected output:

```
==================================================
PYTHON AUTOMATION SCRIPT
==================================================
Custom Message: Processing 100 files in /home/user directory!
Powered by Python automation!
==================================================
Script executed with 2 total arguments
Script name: hello_auto.py

```

### Subtask 4.5: Test Different Execution Methods

1. Test using the direct execution method:

```bash
./hello_auto.py "Direct execution works too!"

```

2. Test with environment variables:

```bash
MESSAGE="Environment variable test" python3 hello_auto.py "$MESSAGE"

```

## Task 5: Create Additional Test Cases

### Subtask 5.1: Create a Test Script

1. Create a simple test script to automate testing:

```bash
nano test_hello_auto.py

```

2. Add the following content:

```python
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

```

3. Save and make executable:

```bash
chmod +x test_hello_auto.py

```

### Subtask 5.2: Run Automated Tests

1. Execute the test script:

```bash
python3 test_hello_auto.py

```

2. Review the test results to ensure all functionality works correctly.

## Troubleshooting Common Issues

### Issue 1: Permission Denied

**Problem**: Getting "Permission denied" when running `./hello_auto.py`

**Solution**:

```bash
chmod +x hello_auto.py

```

### Issue 2: Python Not Found

**Problem**: "python3: command not found"

**Solution**: Verify Python installation:

```bash
which python3
sudo apt update && sudo apt install python3

```

### Issue 3: Script Not Found

**Problem**: "No such file or directory"

**Solution**: Ensure you're in the correct directory:

```bash
pwd
ls -la hello_auto.py

```

### Issue 4: Syntax Errors

**Problem**: Script fails with syntax errors

**Solution**: Check indentation and syntax:

```bash
python3 -m py_compile hello_auto.py

```

## Key Concepts Summary

### Python Automation Fundamentals

- **Shebang Line**: `#!/usr/bin/env python3` tells the system which interpreter to use
- **sys.argv**: Provides access to command-line arguments
- **Conditional Logic**: Using `if/else` to handle different scenarios
- **Functions**: Organizing code into reusable blocks
- **String Formatting**: Using f-strings for dynamic output

### Best Practices Demonstrated

- **Documentation**: Using docstrings to explain code purpose
- **Error Handling**: Checking argument length before processing
- **User Feedback**: Providing helpful messages and examples
- **Code Organization**: Separating logic into functions
- **Testing**: Creating automated tests for verification

## Conclusion

Congratulations! You have successfully completed Lab 1: Getting Started with Python for Automation. In this lab, you accomplished the following:

### What You Learned

1. **Python Environment Verification**: You learned how to check Python installation and version on a Linux system
2. **Script Creation**: You created your first Python automation script from scratch
3. **Command-Line Integration**: You implemented command-line argument handling to make scripts interactive and flexible
4. **Testing Methodology**: You tested scripts with various inputs to ensure reliability
5. **Automation Concepts**: You gained hands-on experience with fundamental automation principles

### Why This Matters

Python automation skills are essential in today's technology landscape because they:

- **Increase Efficiency**: Automate repetitive tasks to save time and reduce errors
- **Improve Consistency**: Ensure tasks are performed the same way every time
- **Enable Scalability**: Handle large volumes of work that would be impractical manually
- **Provide Flexibility**: Create reusable scripts that adapt to different scenarios
- **Support Integration**: Connect different systems and tools seamlessly

### Next Steps

You now have a solid foundation for Python automation. The skills you've developed in this lab will serve as building blocks for more advanced automation tasks such as:

- File and directory manipulation
- System administration automation
- Data processing and analysis
- Web scraping and API integration
- Network automation
- Database operations

Keep practicing with different command-line arguments and consider how you might extend these scripts for real-world automation challenges in your environment.