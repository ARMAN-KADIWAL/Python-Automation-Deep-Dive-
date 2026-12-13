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
