# automatic_backup.py

import os
import shutil
import time
from datetime import datetime

import schedule

# Folder containing the files we want to back up
source_folder = r"C:\Users\alanb\projects\python-automation\Backup_Test"

# Folder where backups will be stored
backup_folder = r"C:\Users\alanb\projects\python-automation\Backups"

def create_backup():
    """
    Copy the source folder into a new timestamped backup folder.
    """

    # Make sure the source folder exists
    if not os.path.exists(source_folder):
        print(f"Source folder does not exist: {source_folder}")
        return

    # Create the main backup folder if it does not exist
    os.makedirs(backup_folder, exist_ok=True)

    # Create a timestamp for the backup folder name
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    backup_destination = os.path.join(
        backup_folder,
        f"backup_{timestamp}"
    )

    try:
        # Copy the entire source folder
        shutil.copytree(source_folder, backup_destination)

        print("=" * 50)
        print("Backup completed successfully!")
        print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Saved to: {backup_destination}")
        print("=" * 50)

    except Exception as error:
        print(f"Backup failed: {error}")


# Run a backup every 10 seconds for testing
schedule.every(10).seconds.do(create_backup)

print("Automatic backup program started.")
print("A backup will run every 10 seconds.")
print("Press Ctrl + C to stop the program.")

try:
    while True:
        schedule.run_pending()
        time.sleep(1)

except KeyboardInterrupt:
    print("\nBackup program stopped.")