"""
Project: File Organizer

Description:
Automatically sorts files into folders based on their file extensions.

Skills Demonstrated:
- os module
- shutil module
- File handling
- Directory creation
- Loops
- Dictionaries
- Python automation

Author: Alan Webb
"""

# auto_file_sorter.py

import os
import shutil

# Main folder you want to organize
main_folder = r"C:\Users\alanb\projects\File_Organizer_Test"

# Folder categories
file_types = {
    "Documents": [".pdf", ".docx", ".txt"],
    "Spreadsheets": [".xlsx"],
    "CSV_Files": [".csv"],
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Python_Files": [".py"],
    "Videos": [".mp4", ".mov", ".avi"],
    "Zip_Files": [".zip", ".rar"]
}

# Loop through every item in the main folder
for item in os.listdir(main_folder):

    item_path = os.path.join(main_folder, item)

    # Skip folders
    if os.path.isdir(item_path):
        continue

    # Get file extension
    file_name, file_extension = os.path.splitext(item)
    file_extension = file_extension.lower()

    moved = False

    # Check which category the file belongs to
    for folder_name, extensions in file_types.items():

        if file_extension in extensions:

            folder_path = os.path.join(main_folder, folder_name)

            # Create folder if it does not exist
            if not os.path.exists(folder_path):
                os.makedirs(folder_path)

            # Move file into correct folder
            shutil.move(item_path, os.path.join(folder_path, item))

            print(f"Moved {item} to {folder_name}")
            moved = True
            break

    # Files that do not match known extensions
    if not moved:
        other_folder = os.path.join(main_folder, "Other")

        if not os.path.exists(other_folder):
            os.makedirs(other_folder)

        shutil.move(item_path, os.path.join(other_folder, item))
        print(f"Moved {item} to Other")

print("=" * 40)
print(" File Organization Complete!")
print("=" * 40)