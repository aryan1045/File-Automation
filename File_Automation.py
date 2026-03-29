import os
import shutil
import logging
from datetime import datetime

# Setup logging
log_file = "file_automation.log"
logging.basicConfig(
    filename=log_file,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def rename_files(folder_path, prefix):
    try:
        files = os.listdir(folder_path)
        for i, file in enumerate(files):
            old_path = os.path.join(folder_path, file)
            if os.path.isfile(old_path):
                new_name = f"{prefix}_{i+1}{os.path.splitext(file)[1]}"
                new_path = os.path.join(folder_path, new_name)
                os.rename(old_path, new_path)
                logging.info(f"Renamed: {file} → {new_name}")
        print(" Files renamed successfully")
    except Exception as e:
        logging.error(f"Error in renaming files: {e}")
        print(" Error occurred while renaming")

def sort_files(folder_path):
    try:
        files = os.listdir(folder_path)
        for file in files:
            file_path = os.path.join(folder_path, file)
            if os.path.isfile(file_path):
                ext = file.split('.')[-1]
                folder_name = ext.upper() + "_Files"
                new_folder = os.path.join(folder_path, folder_name)

                if not os.path.exists(new_folder):
                    os.makedirs(new_folder)

                shutil.move(file_path, os.path.join(new_folder, file))
                logging.info(f"Moved: {file} → {folder_name}/")
        print(" Files sorted successfully")
    except Exception as e:
        logging.error(f"Error in sorting files: {e}")
        print(" Error occurred while sorting")

def clean_files(folder_path, extensions):
    try:
        files = os.listdir(folder_path)
        for file in files:
            if any(file.endswith(ext) for ext in extensions):
                file_path = os.path.join(folder_path, file)
                os.remove(file_path)
                logging.info(f"Deleted: {file}")
        print(" Unwanted files deleted")
    except Exception as e:
        logging.error(f"Error in cleaning files: {e}")
        print(" Error occurred while cleaning")

def main():
    print("File Automation Tool")
    folder = input("Enter folder path: ")

    if not os.path.exists(folder):
        print("Invalid folder path")
        return

    print("\nChoose Operation:")
    print("1. Rename Files")
    print("2. Sort Files")
    print("3. Clean Files")

    choice = input("Enter choice (1/2/3): ")

    if choice == "1":
        prefix = input("Enter prefix for files: ")
        rename_files(folder, prefix)

    elif choice == "2":
        sort_files(folder)

    elif choice == "3":
        ext_input = input("Enter extensions to delete (comma separated, e.g. .tmp,.log): ")
        extensions = [ext.strip() for ext in ext_input.split(',')]
        clean_files(folder, extensions)

    else:
        print("Invalid choice")

if __name__ == "__main__":
    main()
