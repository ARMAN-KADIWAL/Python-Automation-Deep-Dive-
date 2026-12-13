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
