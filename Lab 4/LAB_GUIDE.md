# Lab 4: Introduction to System Administration Automation

## Objectives

By the end of this lab, students will be able to:

- Understand the fundamentals of system administration automation using Python
- Create Python scripts that interact with Linux system commands using subprocess
- Implement user management functionality including adding users and setting passwords
- Parse system files like /etc/passwd to extract user information
- Implement error handling and validation in system administration scripts
- Create comprehensive logging systems for administrative operations
- Apply best practices for secure and reliable automation scripts

## Prerequisites

Before starting this lab, students should have:

- Basic knowledge of Linux command line operations
- Understanding of fundamental Python programming concepts (variables, functions, loops, conditionals)
- Familiarity with file operations in Python
- Basic understanding of Linux user management concepts
- Knowledge of text file parsing and string manipulation in Python

## Ready-to-Use Cloud Machines

Al Nafi provides pre-configured Linux-based cloud machines for this lab. Simply click **Start Lab** to access your dedicated environment. No need to build your own virtual machine or configure additional software - everything is ready to use.

## Lab Environment Setup

Your cloud machine comes with:

- Ubuntu Linux operating system
- Python 3.x pre-installed
- Text editors (nano, vim) available
- Root/sudo access for system administration tasks
- All necessary system tools and utilities

## Task 1: Create Basic User Manager Script

### Subtask 1.1: Create the Initial Script Structure

First, let's create the foundation for our user management script.

1. Open a terminal in your cloud machine
2. Create a new directory for this lab:

```bash
mkdir ~/lab4_automation
cd ~/lab4_automation

```

3. Create the main Python script file:

```bash
touch user_manager.py
chmod +x user_manager.py

```

4. Open the file in a text editor:

```bash
nano user_manager.py

```

5. Add the initial script structure:

```python
#!/usr/bin/env python3
"""
System Administration Automation Script
Lab 4: User Management Automation
"""

import subprocess
import sys
import os
import logging
from datetime import datetime

def setup_logging():
    """Configure logging for administrative operations"""
    logging.basicConfig(
        filename='admin_tasks.log',
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Also log to console
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    formatter = logging.Formatter('%(levelname)s - %(message)s')
    console_handler.setFormatter(formatter)
    logging.getLogger().addHandler(console_handler)

def main():
    """Main function to run the user manager"""
    setup_logging()
    logging.info("User Manager Script Started")
    print("System Administration User Manager")
    print("=" * 40)

if __name__ == "__main__":
    main()

```

6. Save and exit the editor (Ctrl+X, then Y, then Enter in nano)
7. Test the initial script:

```bash
python3 user_manager.py

```

You should see the welcome message and a log file should be created.

### Subtask 1.2: Implement User Creation Functionality

Now let's add the core functionality to create users with passwords.

1. Open the script again:

```bash
nano user_manager.py

```

2. Add the user creation function after the setup_logging function:

```python
def run_command(command, input_data=None):
    """
    Execute a system command safely with error handling
    """
    try:
        if input_data:
            process = subprocess.run(
                command,
                input=input_data,
                text=True,
                capture_output=True,
                check=True
            )
        else:
            process = subprocess.run(
                command,
                capture_output=True,
                text=True,
                check=True
            )
        return True, process.stdout.strip()
    except subprocess.CalledProcessError as e:
        return False, e.stderr.strip()
    except Exception as e:
        return False, str(e)

def create_user(username, password):
    """
    Create a new user with specified username and password
    """
    logging.info(f"Attempting to create user: {username}")
    
    # Check if running with sufficient privileges
    if os.geteuid() != 0:
        error_msg = "This script must be run with sudo privileges to create users"
        logging.error(error_msg)
        print(f"ERROR: {error_msg}")
        return False
    
    try:
        # Create the user
        useradd_command = ["useradd", "-m", "-s", "/bin/bash", username]
        success, output = run_command(useradd_command)
        
        if not success:
            logging.error(f"Failed to create user {username}: {output}")
            print(f"ERROR: Failed to create user {username}: {output}")
            return False
        
        logging.info(f"User {username} created successfully")
        print(f"SUCCESS: User {username} created successfully")
        
        # Set the password
        passwd_command = ["passwd", username]
        password_input = f"{password}\n{password}\n"
        success, output = run_command(passwd_command, password_input)
        
        if not success:
            logging.error(f"Failed to set password for user {username}: {output}")
            print(f"ERROR: Failed to set password for user {username}: {output}")
            return False
        
        logging.info(f"Password set successfully for user {username}")
        print(f"SUCCESS: Password set successfully for user {username}")
        return True
        
    except Exception as e:
        error_msg = f"Unexpected error creating user {username}: {str(e)}"
        logging.error(error_msg)
        print(f"ERROR: {error_msg}")
        return False

```

3. Update the main function to include user creation:

```python
def main():
    """Main function to run the user manager"""
    setup_logging()
    logging.info("User Manager Script Started")
    print("System Administration User Manager")
    print("=" * 40)
    
    while True:
        print("\nOptions:")
        print("1. Create new user")
        print("2. Exit")
        
        choice = input("\nEnter your choice (1-2): ").strip()
        
        if choice == "1":
            username = input("Enter username: ").strip()
            if not username:
                print("ERROR: Username cannot be empty")
                continue
                
            password = input("Enter password: ").strip()
            if not password:
                print("ERROR: Password cannot be empty")
                continue
                
            create_user(username, password)
            
        elif choice == "2":
            logging.info("User Manager Script Ended")
            print("Goodbye!")
            break
        else:
            print("ERROR: Invalid choice. Please enter 1 or 2.")

```

4. Save and exit the editor
5. Test the user creation functionality:

```bash
sudo python3 user_manager.py

```

Try creating a test user when prompted. Use a simple username like "testuser1" and a password like "password123".

## Task 2: Extend Script to List All Users

### Subtask 2.1: Implement User Listing Functionality

Now let's add the ability to list all users from the /etc/passwd file.

1. Open the script:

```bash
nano user_manager.py

```

2. Add the user listing function after the create_user function:

```python
def list_all_users():
    """
    List all users from /etc/passwd file
    """
    logging.info("Listing all system users")
    
    try:
        with open('/etc/passwd', 'r') as passwd_file:
            users = []
            for line in passwd_file:
                # Parse each line of /etc/passwd
                # Format: username:password:uid:gid:gecos:home:shell
                parts = line.strip().split(':')
                if len(parts) >= 7:
                    username = parts[0]
                    uid = parts[2]
                    home_dir = parts[5]
                    shell = parts[6]
                    
                    users.append({
                        'username': username,
                        'uid': uid,
                        'home': home_dir,
                        'shell': shell
                    })
            
            # Display users in a formatted table
            print(f"\nTotal users found: {len(users)}")
            print("-" * 80)
            print(f"{'Username':<15} {'UID':<8} {'Home Directory':<25} {'Shell':<20}")
            print("-" * 80)
            
            for user in users:
                print(f"{user['username']:<15} {user['uid']:<8} {user['home']:<25} {user['shell']:<20}")
            
            logging.info(f"Listed {len(users)} users successfully")
            return users
            
    except FileNotFoundError:
        error_msg = "/etc/passwd file not found"
        logging.error(error_msg)
        print(f"ERROR: {error_msg}")
        return []
    except Exception as e:
        error_msg = f"Error reading user list: {str(e)}"
        logging.error(error_msg)
        print(f"ERROR: {error_msg}")
        return []

def list_regular_users():
    """
    List only regular users (UID >= 1000, excluding system users)
    """
    logging.info("Listing regular users only")
    
    all_users = list_all_users()
    regular_users = []
    
    print(f"\nRegular Users (UID >= 1000):")
    print("-" * 80)
    print(f"{'Username':<15} {'UID':<8} {'Home Directory':<25} {'Shell':<20}")
    print("-" * 80)
    
    for user in all_users:
        try:
            uid = int(user['uid'])
            if uid >= 1000:
                regular_users.append(user)
                print(f"{user['username']:<15} {user['uid']:<8} {user['home']:<25} {user['shell']:<20}")
        except ValueError:
            continue
    
    print(f"\nTotal regular users: {len(regular_users)}")
    logging.info(f"Found {len(regular_users)} regular users")
    return regular_users

```

3. Update the main function to include the new listing options:

```python
def main():
    """Main function to run the user manager"""
    setup_logging()
    logging.info("User Manager Script Started")
    print("System Administration User Manager")
    print("=" * 40)
    
    while True:
        print("\nOptions:")
        print("1. Create new user")
        print("2. List all users")
        print("3. List regular users only")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == "1":
            username = input("Enter username: ").strip()
            if not username:
                print("ERROR: Username cannot be empty")
                continue
                
            password = input("Enter password: ").strip()
            if not password:
                print("ERROR: Password cannot be empty")
                continue
                
            create_user(username, password)
            
        elif choice == "2":
            list_all_users()
            
        elif choice == "3":
            list_regular_users()
            
        elif choice == "4":
            logging.info("User Manager Script Ended")
            print("Goodbye!")
            break
        else:
            print("ERROR: Invalid choice. Please enter 1-4.")

```

4. Save and exit the editor
5. Test the user listing functionality:

```bash
python3 user_manager.py

```

Try options 2 and 3 to see all users and regular users respectively.

## Task 3: Add User Existence Checking

### Subtask 3.1: Implement User Existence Validation

Let's add functionality to check if a user exists before creating them.

1. Open the script:

```bash
nano user_manager.py

```

2. Add the user existence checking function after the list functions:

```python
def user_exists(username):
    """
    Check if a user already exists in the system
    """
    try:
        with open('/etc/passwd', 'r') as passwd_file:
            for line in passwd_file:
                parts = line.strip().split(':')
                if len(parts) >= 1 and parts[0] == username:
                    return True
        return False
    except Exception as e:
        logging.error(f"Error checking user existence: {str(e)}")
        return False

def get_user_info(username):
    """
    Get detailed information about a specific user
    """
    try:
        with open('/etc/passwd', 'r') as passwd_file:
            for line in passwd_file:
                parts = line.strip().split(':')
                if len(parts) >= 7 and parts[0] == username:
                    return {
                        'username': parts[0],
                        'uid': parts[2],
                        'gid': parts[3],
                        'gecos': parts[4],
                        'home': parts[5],
                        'shell': parts[6]
                    }
        return None
    except Exception as e:
        logging.error(f"Error getting user info: {str(e)}")
        return None

def check_user_status():
    """
    Interactive function to check if a user exists and show their details
    """
    username = input("Enter username to check: ").strip()
    if not username:
        print("ERROR: Username cannot be empty")
        return
    
    logging.info(f"Checking existence of user: {username}")
    
    if user_exists(username):
        print(f"\nUser '{username}' EXISTS in the system")
        user_info = get_user_info(username)
        if user_info:
            print("\nUser Details:")
            print("-" * 40)
            print(f"Username: {user_info['username']}")
            print(f"User ID (UID): {user_info['uid']}")
            print(f"Group ID (GID): {user_info['gid']}")
            print(f"Full Name/Description: {user_info['gecos']}")
            print(f"Home Directory: {user_info['home']}")
            print(f"Shell: {user_info['shell']}")
        logging.info(f"User {username} exists - details displayed")
    else:
        print(f"\nUser '{username}' does NOT exist in the system")
        logging.info(f"User {username} does not exist")

```

3. Update the create_user function to include existence checking:

```python
def create_user(username, password):
    """
    Create a new user with specified username and password
    """
    logging.info(f"Attempting to create user: {username}")
    
    # Check if running with sufficient privileges
    if os.geteuid() != 0:
        error_msg = "This script must be run with sudo privileges to create users"
        logging.error(error_msg)
        print(f"ERROR: {error_msg}")
        return False
    
    # Check if user already exists
    if user_exists(username):
        error_msg = f"User '{username}' already exists in the system"
        logging.warning(error_msg)
        print(f"WARNING: {error_msg}")
        
        # Show existing user details
        user_info = get_user_info(username)
        if user_info:
            print(f"Existing user details - UID: {user_info['uid']}, Home: {user_info['home']}")
        
        return False
    
    try:
        # Create the user
        useradd_command = ["useradd", "-m", "-s", "/bin/bash", username]
        success, output = run_command(useradd_command)
        
        if not success:
            logging.error(f"Failed to create user {username}: {output}")
            print(f"ERROR: Failed to create user {username}: {output}")
            return False
        
        logging.info(f"User {username} created successfully")
        print(f"SUCCESS: User {username} created successfully")
        
        # Set the password
        passwd_command = ["passwd", username]
        password_input = f"{password}\n{password}\n"
        success, output = run_command(passwd_command, password_input)
        
        if not success:
            logging.error(f"Failed to set password for user {username}: {output}")
            print(f"ERROR: Failed to set password for user {username}: {output}")
            return False
        
        logging.info(f"Password set successfully for user {username}")
        print(f"SUCCESS: Password set successfully for user {username}")
        return True
        
    except Exception as e:
        error_msg = f"Unexpected error creating user {username}: {str(e)}"
        logging.error(error_msg)
        print(f"ERROR: {error_msg}")
        return False

```

4. Update the main function to include the user checking option:

```python
def main():
    """Main function to run the user manager"""
    setup_logging()
    logging.info("User Manager Script Started")
    print("System Administration User Manager")
    print("=" * 40)
    
    while True:
        print("\nOptions:")
        print("1. Create new user")
        print("2. List all users")
        print("3. List regular users only")
        print("4. Check if user exists")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == "1":
            username = input("Enter username: ").strip()
            if not username:
                print("ERROR: Username cannot be empty")
                continue
                
            password = input("Enter password: ").strip()
            if not password:
                print("ERROR: Password cannot be empty")
                continue
                
            create_user(username, password)
            
        elif choice == "2":
            list_all_users()
            
        elif choice == "3":
            list_regular_users()
            
        elif choice == "4":
            check_user_status()
            
        elif choice == "5":
            logging.info("User Manager Script Ended")
            print("Goodbye!")
            break
        else:
            print("ERROR: Invalid choice. Please enter 1-5.")

```

5. Save and exit the editor
6. Test the user existence checking:

```bash
python3 user_manager.py

```

Try option 4 to check for existing users, then try to create a user that already exists.

## Task 4: Implement Comprehensive Logging

### Subtask 4.1: Enhance Logging System

Let's improve our logging system to capture all operations comprehensively.

1. Open the script:

```bash
nano user_manager.py

```

2. Update the setup_logging function with more detailed configuration:

```python
def setup_logging():
    """Configure comprehensive logging for administrative operations"""
    # Create logs directory if it doesn't exist
    if not os.path.exists('logs'):
        os.makedirs('logs')
    
    # Configure main logger
    logging.basicConfig(
        filename='logs/admin_tasks.log',
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - [%(funcName)s:%(lineno)d] - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Also log to console
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    formatter = logging.Formatter('%(levelname)s - %(message)s')
    console_handler.setFormatter(formatter)
    logging.getLogger().addHandler(console_handler)
    
    # Log session start
    logging.info("=" * 60)
    logging.info("NEW SESSION STARTED")
    logging.info(f"Script executed by user: {os.getenv('USER', 'unknown')}")
    logging.info(f"Working directory: {os.getcwd()}")
    logging.info("=" * 60)

def log_system_info():
    """Log basic system information"""
    try:
        # Get system information
        success, hostname = run_command(['hostname'])
        if success:
            logging.info(f"System hostname: {hostname}")
        
        success, uptime = run_command(['uptime'])
        if success:
            logging.info(f"System uptime: {uptime}")
            
        success, whoami = run_command(['whoami'])
        if success:
            logging.info(f"Current user: {whoami}")
            
    except Exception as e:
        logging.error(f"Failed to log system info: {str(e)}")

def view_logs():
    """Display recent log entries"""
    log_file = 'logs/admin_tasks.log'
    
    if not os.path.exists(log_file):
        print("No log file found.")
        return
    
    try:
        print("\nRecent Log Entries (last 20 lines):")
        print("=" * 80)
        
        with open(log_file, 'r') as f:
            lines = f.readlines()
            recent_lines = lines[-20:] if len(lines) > 20 else lines
            
            for line in recent_lines:
                print(line.strip())
                
        print("=" * 80)
        logging.info("Log file viewed by user")
        
    except Exception as e:
        error_msg = f"Error reading log file: {str(e)}"
        print(f"ERROR: {error_msg}")
        logging.error(error_msg)

def generate_user_report():
    """Generate a comprehensive user report and log it"""
    logging.info("Generating comprehensive user report")
    
    try:
        all_users = list_all_users()
        regular_users = [u for u in all_users if int(u['uid']) >= 1000]
        system_users = [u for u in all_users if int(u['uid']) < 1000]
        
        report = f"""
USER SYSTEM REPORT - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
{'=' * 60}
Total Users: {len(all_users)}
Regular Users (UID >= 1000): {len(regular_users)}
System Users (UID < 1000): {len(system_users)}

REGULAR USERS:
{'-' * 40}
"""
        
        for user in regular_users:
            report += f"  {user['username']} (UID: {user['uid']}, Home: {user['home']})\n"
        
        print(report)
        logging.info("User report generated successfully")
        logging.info(f"Report summary - Total: {len(all_users)}, Regular: {len(regular_users)}, System: {len(system_users)}")
        
        # Save report to file
        report_file = f"logs/user_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(report_file, 'w') as f:
            f.write(report)
        
        print(f"\nReport saved to: {report_file}")
        logging.info(f"Report saved to file: {report_file}")
        
    except Exception as e:
        error_msg = f"Error generating user report: {str(e)}"
        print(f"ERROR: {error_msg}")
        logging.error(error_msg)

```

3. Update the main function to include new logging features:

```python
def main():
    """Main function to run the user manager"""
    setup_logging()
    log_system_info()
    logging.info("User Manager Script Started")
    
    print("System Administration User Manager")
    print("=" * 40)
    
    while True:
        print("\nOptions:")
        print("1. Create new user")
        print("2. List all users")
        print("3. List regular users only")
        print("4. Check if user exists")
        print("5. Generate user report")
        print("6. View recent logs")
        print("7. Exit")
        
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == "1":
            username = input("Enter username: ").strip()
            if not username:
                print("ERROR: Username cannot be empty")
                continue
                
            password = input("Enter password: ").strip()
            if not password:
                print("ERROR: Password cannot be empty")
                continue
                
            create_user(username, password)
            
        elif choice == "2":
            list_all_users()
            
        elif choice == "3":
            list_regular_users()
            
        elif choice == "4":
            check_user_status()
            
        elif choice == "5":
            generate_user_report()
            
        elif choice == "6":
            view_logs()
            
        elif choice == "7":
            logging.info("User Manager Script Ended by user choice")
            logging.info("SESSION ENDED")
            logging.info("=" * 60)
            print("Goodbye!")
            break
        else:
            print("ERROR: Invalid choice. Please enter 1-7.")
            logging.warning(f"Invalid menu choice entered: {choice}")

```

4. Save and exit the editor
5. Test the enhanced logging system:

```bash
sudo python3 user_manager.py

```

Try all the options, especially options 5 and 6 to see the reporting and logging features.

## Task 5: Create Additional Utility Functions

### Subtask 5.1: Add User Deletion and Advanced Features

Let's add some additional useful features to make our script more comprehensive.

1. Open the script:

```bash
nano user_manager.py

```

2. Add user deletion and additional utility functions:

```python
def delete_user(username):
    """
    Delete a user from the system (with confirmation)
    """
    logging.info(f"Attempting to delete user: {username}")
    
    # Check if running with sufficient privileges
    if os.geteuid() != 0:
        error_msg = "This script must be run with sudo privileges to delete users"
        logging.error(error_msg)
        print(f"ERROR: {error_msg}")
        return False
    
    # Check if user exists
    if not user_exists(username):
        error_msg = f"User '{username}' does not exist in the system"
        logging.warning(error_msg)
        print(f"WARNING: {error_msg}")
        return False
    
    # Show user details before deletion
    user_info = get_user_info(username)
    if user_info:
        print(f"\nUser to be deleted:")
        print(f"Username: {user_info['username']}")
        print(f"UID: {user_info['uid']}")
        print(f"Home Directory: {user_info['home']}")
    
    # Confirmation
    confirm = input(f"\nAre you sure you want to delete user '{username}'? (yes/no): ").strip().lower()
    if confirm not in ['yes', 'y']:
        print("User deletion cancelled.")
        logging.info(f"User deletion cancelled for: {username}")
        return False
    
    try:
        # Delete user and home directory
        userdel_command = ["userdel", "-r", username]
        success, output = run_command(userdel_command)
        
        if not success:
            logging.error(f"Failed to delete user {username}: {output}")
            print(f"ERROR: Failed to delete user {username}: {output}")
            return False
        
        logging.info(f"User {username} deleted successfully")
        print(f"SUCCESS: User {username} deleted successfully")
        return True
        
    except Exception as e:
        error_msg = f"Unexpected error deleting user {username}: {str(e)}"
        logging.error(error_msg)
        print(f"ERROR: {error_msg}")
        return False

def search_users():
    """
    Search for users by username pattern
    """
    pattern = input("Enter search pattern (username): ").strip()
    if not pattern:
        print("ERROR: Search pattern cannot be empty")
        return
    
    logging.info(f"Searching for users matching pattern: {pattern}")
    
    try:
        matching_users = []
        with open('/etc/passwd', 'r') as passwd_file:
            for line in passwd_file:
                parts = line.strip().split(':')
                if len(parts) >= 7:
                    username = parts[0]
                    if pattern.lower() in username.lower():
                        matching_users.append({
                            'username': username,
                            'uid': parts[2],
                            'home': parts[5],
                            'shell': parts[6]
                        })
        
        if matching_users:
            print(f"\nFound {len(matching_users)} users matching '{pattern}':")
            print("-" * 80)
            print(f"{'Username':<15} {'UID':<8} {'Home Directory':<25} {'Shell':<20}")
            print("-" * 80)
            
            for user in matching_users:
                print(f"{user['username']:<15} {user['uid']:<8} {user['home']:<25} {user['shell']:<20}")
            
            logging.info(f"Search completed - found {len(matching_users)} matching users")
        else:
            print(f"No users found matching pattern '{pattern}'")
            logging.info(f"Search completed - no users found matching pattern: {pattern}")
            
    except Exception as e:
        error_msg = f"Error searching users: {str(e)}"
        print(f"ERROR: {error_msg}")
        logging.error(error_msg)

def backup_user_data():
    """
    Create a backup of user-related system files
    """
    logging.info("Creating backup of user data")
    
    try:
        backup_dir = f"backups/user_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        os.makedirs(backup_dir, exist_ok=True)
        
        # Files to backup
        files_to_backup = [
            '/etc/passwd',
            '/etc/group',
            '/etc/shadow'
        ]
        
        backed_up_files = []
        
        for file_path in files_to_backup:
            if os.path.exists(file_path):
                try:
                    filename = os.path.basename(file_path)
                    backup_path = os.path.join(backup_dir, filename)
                    
                    # Copy file
                    success, output = run_command(['cp', file_path, backup_path])
                    if success:
                        backed_up_files.append(filename)
                        logging.info(f"Backed up {file_path} to {backup_path}")
                    else:
                        logging.error(f"Failed to backup {file_path}: {output}")
                        
                except Exception as e:
                    logging.error(f"Error backing up {file_path}: {str(e)}")
        
        if backed_up_files:
            print(f"\nBackup created successfully in: {backup_dir}")
            print(f"Files backed up: {', '.join(backed_up_files)}")
            logging.info(f"Backup completed - {len(backed_up_files)} files backed up to {backup_dir}")
        else:
            print("No files were backed up")
            logging.warning("Backup completed but no files were backed up")
            
    except Exception as e:
        error_msg = f"Error creating backup: {str(e)}"
        print(f"ERROR: {error_msg}")
        logging.error(error_msg)

```

3. Update the main function to include all new features:

```python
def main():
    """Main function to run the user manager"""
    setup_logging()
    log_system_info()
    logging.info("User Manager Script Started")
    
    print("System Administration User Manager")