# robust_file_sorter.py

import os
import shutil
import logging

# -----------------------------
# Configure Logging
# -----------------------------
logging.basicConfig(
    filename="file_operations.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# -----------------------------
# Main Folder
# -----------------------------
main_folder = r"C:\Users\alanb\projects\File_Organizer_Test_2"

# -----------------------------
# File Categories
# -----------------------------
file_types = {
    "Documents": [".pdf", ".docx", ".txt"],
    "Spreadsheets": [".xlsx"],
    "CSV_Files": [".csv"],
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Python_Files": [".py"],
    "Videos": [".mp4", ".mov", ".avi"],
    "Zip_Files": [".zip", ".rar"]
}

# -----------------------------
# Organize Files
# -----------------------------
for file in os.listdir(main_folder):

    file_path = os.path.join(main_folder, file)

    # Skip folders
    if os.path.isdir(file_path):
        continue

    try:

        # Get extension
        file_name, file_extension = os.path.splitext(file)
        file_extension = file_extension.lower()

        moved = False

        # Check each folder category
        for folder_name, extensions in file_types.items():

            if file_extension in extensions:

                destination_folder = os.path.join(main_folder, folder_name)

                # Create folder if it doesn't exist
                os.makedirs(destination_folder, exist_ok=True)

                # Move file
                shutil.move(
                    file_path,
                    os.path.join(destination_folder, file)
                )

                print(f"Moved {file} -> {folder_name}")
                logging.info(f"Moved {file} to {folder_name}")

                moved = True
                break

        # If no matching extension
        if not moved:

            other_folder = os.path.join(main_folder, "Other")
            os.makedirs(other_folder, exist_ok=True)

            shutil.move(
                file_path,
                os.path.join(other_folder, file)
            )

            print(f"Moved {file} -> Other")
            logging.info(f"Moved {file} to Other")

    except PermissionError:

        print(f"Permission denied: {file}")
        logging.error(f"Permission denied while moving {file}")

    except FileNotFoundError:

        print(f"File not found: {file}")
        logging.error(f"File not found: {file}")

    except Exception as e:

        print(f"Unexpected error with {file}")
        logging.exception(f"Unexpected error processing {file}: {e}")

# -----------------------------
# Finished
# -----------------------------
print("=" * 40)
print(" File Organization Complete!")
print("=" * 40)

logging.info("File organization completed successfully.")