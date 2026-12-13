# Lab 2: Automating File Operations with Python

## Objectives

By the end of this lab, students will be able to:

- Create and manage directories programmatically using Python
- Generate text files and write content to them using Python scripts
- List and filter files in a directory based on file extensions
- Implement user input functionality for interactive file operations
- Delete files programmatically based on user selection
- Understand basic file system automation concepts using Python

## Prerequisites

Before starting this lab, students should have:

- Basic understanding of Python programming concepts (variables, functions, loops)
- Familiarity with Linux command line basics
- Knowledge of Python data types (strings, lists)
- Understanding of basic file operations concepts

## Ready-to-Use Cloud Machines

Al Nafi provides Linux-based cloud machines with Python pre-installed. Simply click **Start Lab** to access your dedicated Linux environment. No need to build your own virtual machine or install additional software.

## Lab Environment Setup

Your cloud machine comes with:

- Python 3.x pre-installed
- Text editor (nano, vim, or gedit)
- All necessary permissions for file operations

## Task 1: Creating the Main Script Structure

### Subtask 1.1: Create the Working Directory

First, let's create a dedicated directory for our lab work and navigate to it.

```bash
mkdir ~/python_file_automation
cd ~/python_file_automation

```

### Subtask 1.2: Create the Main Script File

Create the main Python script file that will contain all our automation code.

```bash
touch file_manager.py

```

### Subtask 1.3: Open the Script for Editing

Open the script file using your preferred text editor:

```bash
nano file_manager.py

```

## Task 2: Implementing Directory Creation Functionality

### Subtask 2.1: Import Required Modules

Add the necessary Python modules at the beginning of your script:

```python
import os
import sys

def create_automation_folder():
    """Create the automation_lab folder if it doesn't exist"""
    folder_name = "automation_lab"
    
    try:
        # Create the folder
        os.makedirs(folder_name, exist_ok=True)
        print(f"Folder '{folder_name}' created successfully!")
        return folder_name
    except Exception as e:
        print(f"Error creating folder: {e}")
        return None

```

### Subtask 2.2: Test Directory Creation

Add a test function to verify the folder creation:

```python
def verify_folder_creation(folder_name):
    """Verify that the folder was created successfully"""
    if os.path.exists(folder_name) and os.path.isdir(folder_name):
        print(f"Verification: Folder '{folder_name}' exists and is accessible")
        return True
    else:
        print(f"Verification failed: Folder '{folder_name}' not found")
        return False

```

## Task 3: Creating and Writing to Text Files

### Subtask 3.1: Implement File Creation Function

Add the following function to create the three required text files:

```python
def create_text_files(folder_name):
    """Create three text files with sample content"""
    files_data = {
        "task1.txt": "This is the content for Task 1.\nAutomating file operations is powerful!\nPython makes it easy to manage files.",
        "task2.txt": "Welcome to Task 2 file.\nThis file contains sample data for automation testing.\nFile operations are essential for system administration.",
        "task3.txt": "Task 3 file content here.\nLearning Python file automation helps in daily tasks.\nThis is the final sample file for our lab."
    }
    
    created_files = []
    
    for filename, content in files_data.items():
        file_path = os.path.join(folder_name, filename)
        try:
            with open(file_path, 'w') as file:
                file.write(content)
            print(f"Created and wrote content to: {filename}")
            created_files.append(filename)
        except Exception as e:
            print(f"Error creating file {filename}: {e}")
    
    return created_files

```

### Subtask 3.2: Add File Verification Function

Create a function to verify that files were created with content:

```python
def verify_files_created(folder_name, expected_files):
    """Verify that all expected files were created with content"""
    print("\n--- File Verification ---")
    
    for filename in expected_files:
        file_path = os.path.join(folder_name, filename)
        if os.path.exists(file_path):
            # Check file size to ensure content was written
            file_size = os.path.getsize(file_path)
            print(f"✓ {filename} - Size: {file_size} bytes")
        else:
            print(f"✗ {filename} - File not found")

```

## Task 4: Listing Text Files in the Directory

### Subtask 4.1: Implement File Listing Function

Add a function to list all .txt files in the automation_lab folder:

```python
def list_txt_files(folder_name):
    """List all .txt files in the specified folder"""
    print(f"\n--- Listing .txt files in '{folder_name}' ---")
    
    try:
        # Get all files in the directory
        all_files = os.listdir(folder_name)
        
        # Filter for .txt files
        txt_files = [file for file in all_files if file.endswith('.txt')]
        
        if txt_files:
            print(f"Found {len(txt_files)} .txt files:")
            for i, filename in enumerate(txt_files, 1):
                file_path = os.path.join(folder_name, filename)
                file_size = os.path.getsize(file_path)
                print(f"{i}. {filename} ({file_size} bytes)")
            return txt_files
        else:
            print("No .txt files found in the directory.")
            return []
            
    except Exception as e:
        print(f"Error listing files: {e}")
        return []

```

### Subtask 4.2: Add File Content Preview Function

Create a function to show a preview of file contents:

```python
def preview_file_content(folder_name, filename):
    """Show a preview of the file content"""
    file_path = os.path.join(folder_name, filename)
    
    try:
        with open(file_path, 'r') as file:
            content = file.read()
            print(f"\n--- Preview of {filename} ---")
            # Show first 100 characters
            preview = content[:100] + "..." if len(content) > 100 else content
            print(preview)
            print(f"--- End of preview ---")
    except Exception as e:
        print(f"Error reading file {filename}: {e}")

```

## Task 5: Implementing File Deletion Functionality

### Subtask 5.1: Create Interactive File Deletion Function

Add a function that allows users to select and delete files:

```python
def delete_file_interactive(folder_name):
    """Allow user to select and delete a file interactively"""
    print("\n--- File Deletion Menu ---")
    
    # First, list available files
    txt_files = list_txt_files(folder_name)
    
    if not txt_files:
        print("No files available to delete.")
        return
    
    print("\nSelect a file to delete:")
    print("0. Cancel (don't delete anything)")
    
    try:
        choice = input("\nEnter your choice (0 to cancel): ").strip()
        
        if choice == '0':
            print("Deletion cancelled.")
            return
        
        # Check if user entered a filename directly
        if choice in txt_files:
            filename_to_delete = choice
        else:
            # Try to parse as a number
            try:
                file_index = int(choice) - 1
                if 0 <= file_index < len(txt_files):
                    filename_to_delete = txt_files[file_index]
                else:
                    print("Invalid selection. Please try again.")
                    return
            except ValueError:
                print("Invalid input. Please enter a number or filename.")
                return
        
        # Confirm deletion
        confirm = input(f"Are you sure you want to delete '{filename_to_delete}'? (yes/no): ").strip().lower()
        
        if confirm in ['yes', 'y']:
            file_path = os.path.join(folder_name, filename_to_delete)
            os.remove(file_path)
            print(f"File '{filename_to_delete}' has been deleted successfully!")
        else:
            print("Deletion cancelled.")
            
    except Exception as e:
        print(f"Error during file deletion: {e}")

```

### Subtask 5.2: Add Safe Deletion Function

Create a function with additional safety checks:

```python
def safe_delete_file(folder_name, filename):
    """Safely delete a file with proper error handling"""
    file_path = os.path.join(folder_name, filename)
    
    # Check if file exists
    if not os.path.exists(file_path):
        print(f"Error: File '{filename}' does not exist.")
        return False
    
    # Check if it's actually a file (not a directory)
    if not os.path.isfile(file_path):
        print(f"Error: '{filename}' is not a regular file.")
        return False
    
    try:
        # Get file info before deletion
        file_size = os.path.getsize(file_path)
        
        # Delete the file
        os.remove(file_path)
        print(f"Successfully deleted '{filename}' ({file_size} bytes)")
        return True
        
    except PermissionError:
        print(f"Error: Permission denied. Cannot delete '{filename}'.")
        return False
    except Exception as e:
        print(f"Error deleting file '{filename}': {e}")
        return False

```

## Task 6: Creating the Main Program Flow

### Subtask 6.1: Implement the Main Function

Create the main function that orchestrates all operations:

```python
def main():
    """Main function to run the file automation lab"""
    print("=== Python File Automation Lab ===")
    print("This script will demonstrate automated file operations.\n")
    
    # Step 1: Create the automation folder
    print("Step 1: Creating automation folder...")
    folder_name = create_automation_folder()
    
    if not folder_name:
        print("Failed to create folder. Exiting.")
        return
    
    # Verify folder creation
    if not verify_folder_creation(folder_name):
        print("Folder verification failed. Exiting.")
        return
    
    # Step 2: Create text files
    print("\nStep 2: Creating text files...")
    created_files = create_text_files(folder_name)
    
    # Verify files were created
    verify_files_created(folder_name, created_files)
    
    # Step 3: List all .txt files
    print("\nStep 3: Listing all .txt files...")
    txt_files = list_txt_files(folder_name)
    
    # Step 4: Show file content previews
    print("\nStep 4: Showing file content previews...")
    for filename in txt_files:
        preview_file_content(folder_name, filename)
    
    # Step 5: Interactive file deletion
    print("\nStep 5: Interactive file deletion...")
    while True:
        current_files = list_txt_files(folder_name)
        if not current_files:
            print("No more files to delete.")
            break
        
        delete_file_interactive(folder_name)
        
        # Ask if user wants to delete another file
        continue_delete = input("\nDo you want to delete another file? (yes/no): ").strip().lower()
        if continue_delete not in ['yes', 'y']:
            break
    
    # Final file listing
    print("\nFinal file listing:")
    list_txt_files(folder_name)
    
    print("\n=== Lab Completed Successfully! ===")

# Run the main function when script is executed
if __name__ == "__main__":
    main()

```

### Subtask 6.2: Add Additional Utility Functions

Add some helpful utility functions:

```python
def show_folder_contents(folder_name):
    """Show all contents of the folder (not just .txt files)"""
    print(f"\n--- All contents in '{folder_name}' ---")
    
    try:
        all_items = os.listdir(folder_name)
        if all_items:
            for item in all_items:
                item_path = os.path.join(folder_name, item)
                if os.path.isdir(item_path):
                    print(f"[DIR]  {item}")
                else:
                    size = os.path.getsize(item_path)
                    print(f"[FILE] {item} ({size} bytes)")
        else:
            print("Folder is empty.")
    except Exception as e:
        print(f"Error reading folder contents: {e}")

def cleanup_lab(folder_name):
    """Optional function to clean up the entire lab folder"""
    import shutil
    
    confirm = input(f"\nDo you want to delete the entire '{folder_name}' folder? (yes/no): ").strip().lower()
    
    if confirm in ['yes', 'y']:
        try:
            shutil.rmtree(folder_name)
            print(f"Folder '{folder_name}' and all its contents have been deleted.")
        except Exception as e:
            print(f"Error deleting folder: {e}")
    else:
        print("Cleanup cancelled.")

```

## Complete Script

Here's the complete **file_manager.py** script:

```python
import os
import sys

def create_automation_folder():
    """Create the automation_lab folder if it doesn't exist"""
    folder_name = "automation_lab"
    
    try:
        os.makedirs(folder_name, exist_ok=True)
        print(f"Folder '{folder_name}' created successfully!")
        return folder_name
    except Exception as e:
        print(f"Error creating folder: {e}")
        return None

def verify_folder_creation(folder_name):
    """Verify that the folder was created successfully"""
    if os.path.exists(folder_name) and os.path.isdir(folder_name):
        print(f"Verification: Folder '{folder_name}' exists and is accessible")
        return True
    else:
        print(f"Verification failed: Folder '{folder_name}' not found")
        return False

def create_text_files(folder_name):
    """Create three text files with sample content"""
    files_data = {
        "task1.txt": "This is the content for Task 1.\nAutomating file operations is powerful!\nPython makes it easy to manage files.",
        "task2.txt": "Welcome to Task 2 file.\nThis file contains sample data for automation testing.\nFile operations are essential for system administration.",
        "task3.txt": "Task 3 file content here.\nLearning Python file automation helps in daily tasks.\nThis is the final sample file for our lab."
    }
    
    created_files = []
    
    for filename, content in files_data.items():
        file_path = os.path.join(folder_name, filename)
        try:
            with open(file_path, 'w') as file:
                file.write(content)
            print(f"Created and wrote content to: {filename}")
            created_files.append(filename)
        except Exception as e:
            print(f"Error creating file {filename}: {e}")
    
    return created_files

def verify_files_created(folder_name, expected_files):
    """Verify that all expected files were created with content"""
    print("\n--- File Verification ---")
    
    for filename in expected_files:
        file_path = os.path.join(folder_name, filename)
        if os.path.exists(file_path):
            file_size = os.path.getsize(file_path)
            print(f"✓ {filename} - Size: {file_size} bytes")
        else:
            print(f"✗ {filename} - File not found")

def list_txt_files(folder_name):
    """List all .txt files in the specified folder"""
    print(f"\n--- Listing .txt files in '{folder_name}' ---")
    
    try:
        all_files = os.listdir(folder_name)
        txt_files = [file for file in all_files if file.endswith('.txt')]
        
        if txt_files:
            print(f"Found {len(txt_files)} .txt files:")
            for i, filename in enumerate(txt_files, 1):
                file_path = os.path.join(folder_name, filename)
                file_size = os.path.getsize(file_path)
                print(f"{i}. {filename} ({file_size} bytes)")
            return txt_files
        else:
            print("No .txt files found in the directory.")
            return []
            
    except Exception as e:
        print(f"Error listing files: {e}")
        return []

def preview_file_content(folder_name, filename):
    """Show a preview of the file content"""
    file_path = os.path.join(folder_name, filename)
    
    try:
        with open(file_path, 'r') as file:
            content = file.read()
            print(f"\n--- Preview of {filename} ---")
            preview = content[:100] + "..." if len(content) > 100 else content
            print(preview)
            print(f"--- End of preview ---")
    except Exception as e:
        print(f"Error reading file {filename}: {e}")

def delete_file_interactive(folder_name):
    """Allow user to select and delete a file interactively"""
    print("\n--- File Deletion Menu ---")
    
    txt_files = list_txt_files(folder_name)
    
    if not txt_files:
        print("No files available to delete.")
        return
    
    print("\nSelect a file to delete:")
    print("0. Cancel (don't delete anything)")
    
    try:
        choice = input("\nEnter your choice (0 to cancel): ").strip()
        
        if choice == '0':
            print("Deletion cancelled.")
            return
        
        if choice in txt_files:
            filename_to_delete = choice
        else:
            try:
                file_index = int(choice) - 1
                if 0 <= file_index < len(txt_files):
                    filename_to_delete = txt_files[file_index]
                else:
                    print("Invalid selection. Please try again.")
                    return
            except ValueError:
                print("Invalid input. Please enter a number or filename.")
                return
        
        confirm = input(f"Are you sure you want to delete '{filename_to_delete}'? (yes/no): ").strip().lower()
        
        if confirm in ['yes', 'y']:
            file_path = os.path.join(folder_name, filename_to_delete)
            os.remove(file_path)
            print(f"File '{filename_to_delete}' has been deleted successfully!")
        else:
            print("Deletion cancelled.")
            
    except Exception as e:
        print(f"Error during file deletion: {e}")

def main():
    """Main function to run the file automation lab"""
    print("=== Python File Automation Lab ===")
    print("This script will demonstrate automated file operations.\n")
    
    print("Step 1: Creating automation folder...")
    folder_name = create_automation_folder()
    
    if not folder_name:
        print("Failed to create folder. Exiting.")
        return
    
    if not verify_folder_creation(folder_name):
        print("Folder verification failed. Exiting.")
        return
    
    print("\nStep 2: Creating text files...")
    created_files = create_text_files(folder_name)
    
    verify_files_created(folder_name, created_files)
    
    print("\nStep 3: Listing all .txt files...")
    txt_files = list_txt_files(folder_name)
    
    print("\nStep 4: Showing file content previews...")
    for filename in txt_files:
        preview_file_content(folder_name, filename)
    
    print("\nStep 5: Interactive file deletion...")
    while True:
        current_files = list_txt_files(folder_name)
        if not current_files:
            print("No more files to delete.")
            break
        
        delete_file_interactive(folder_name)
        
        continue_delete = input("\nDo you want to delete another file? (yes/no): ").strip().lower()
        if continue_delete not in ['yes', 'y']:
            break
    
    print("\nFinal file listing:")
    list_txt_files(folder_name)
    
    print("\n=== Lab Completed Successfully! ===")

if __name__ == "__main__":
    main()

```

## Running the Lab

### Step 1: Save and Execute the Script

Save the file and make it executable:

```bash
# Save the file (Ctrl+X, then Y, then Enter in nano)
# Make the script executable
chmod +x file_manager.py

# Run the script
python3 file_manager.py

```

### Step 2: Follow the Interactive Prompts

The script will guide you through each step:

1. **Folder Creation**: Watch as the automation_lab folder is created
2. **File Creation**: Observe the creation of three text files with content
3. **File Listing**: See all .txt files listed with their sizes
4. **Content Preview**: View previews of each file's content
5. **Interactive Deletion**: Choose files to delete and confirm your choices

### Step 3: Verify Results

Check the results manually using Linux commands:

```bash
# List the contents of the automation_lab folder
ls -la automation_lab/

# View the content of any remaining files
cat automation_lab/task1.txt

```

## Troubleshooting Common Issues

### Issue 1: Permission Denied Error

**Problem**: Script cannot create folders or files **Solution**: Ensure you're running the script from a directory where you have write permissions

```bash
# Check current directory permissions
ls -la .

# If needed, move to home directory
cd ~

```

### Issue 2: Python Module Import Errors

**Problem**: Import statements fail **Solution**: The **os** and **sys** modules are built-in Python modules and should always be available

```bash
# Verify Python installation
python3 --version

# Test module availability
python3 -c "import os, sys; print('Modules imported successfully')"

```

### Issue 3: File Already Exists Error

**Problem**: Script fails when automation_lab folder already exists **Solution**: The script uses **exist_ok=True** parameter to handle this gracefully, but you can manually remove the folder if needed

```bash
# Remove existing folder and contents
rm -rf automation_lab/

```

### Issue 4: Interactive Input Issues

**Problem**: Script doesn't respond to user input **Solution**: Ensure you're running the script in an interactive terminal

```bash
# Run with explicit Python interpreter
python3 -i file_manager.py

```

## Key Concepts Learned

### File System Operations

- **Directory Creation**: Using **os.makedirs()** with **exist_ok** parameter
- **File Writing**: Opening files in write mode and adding content
- **File Reading**: Reading file contents for verification and preview
- **File Deletion**: Safely removing files with proper error handling

### Python Programming Concepts

- **Exception Handling**: Using try-except blocks for robust error management
- **List Comprehensions**: Filtering files by extension efficiently
- **String Methods**: Using **endswith()**, **strip()**, and **lower()** for input processing
- **File Path Operations**: Using **os.path.join()** for cross-platform compatibility

### User Interaction

- **Input Validation**: Checking user input and providing helpful error messages
- **Confirmation Prompts**: Implementing safety checks before destructive operations
- **Menu Systems**: Creating interactive command-line interfaces

## Advanced Extensions

### Extension 1: Add File Backup Functionality

```python
def backup_file(folder_name, filename):
    """Create a backup copy of a file before deletion"""
    import shutil
    
    source_path = os.path.join(folder_name, filename)
    backup_path = os.path.join(folder_name, f"{filename}.backup")
    
    try:
        shutil.copy2(source_path, backup_path)
        print(f"Backup created: {filename}.backup")
        return True
    except Exception as e:
        print(f"Error creating backup: {e}")
        return False

```

### Extension 2: Add File Search Functionality

```python
def search_files_by_content(folder_name, search_term):
    """Search for files containing specific text"""
    matching_files = []
    
    txt_files = [f for f in os.listdir(folder_name) if f.endswith('.txt')]
    
    for filename in txt_files:
        file_path = os.path.join(folder_name, filename)
        try:
            with open(file_path, 'r') as file:
                content = file.read()
                if search_term.lower() in content.lower():
                    matching_files.append(filename)
        except Exception as e:
            print(f"Error searching in {filename}: {e}")
    
    return matching_files

```

## Conclusion

In this lab, you have successfully learned how to automate file operations using Python. You accomplished the following key tasks:

1. **Created a Python script** that programmatically manages file system operations
2. **Automated directory creation** using the os module with proper error handling
3. **Generated multiple text files** with predefined content programmatically
4. **Implemented file listing functionality** that filters files by extension
5. **Built an interactive deletion system** with user input validation and confirmation
6. **Applied best practices** for file operations including error handling and user feedback

### Why This Matters

File automation is a fundamental skill in system administration, data processing, and software development. The techniques you learned in this lab can be applied to:

- **System Administration**: Automating log file management and cleanup tasks
- **Data Processing**: Batch processing of data files and reports
- **Development Workflows**: Automating build processes and file organization
- **Personal Productivity**: Managing personal files and documents efficiently

### Next Steps

To further develop your file automation skills, consider exploring:

- Working with different file formats (CSV, JSON, XML)
- Implementing file compression and archiving
- Adding logging and monitoring to your scripts
- Creating scheduled automation tasks using cron jobs
- Building more complex file processing pipelines

The foundation you've built in this lab provides a solid starting point for more advanced file automation projects and system administration tasks.