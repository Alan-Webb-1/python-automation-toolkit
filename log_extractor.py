import re
import csv
import os

# File paths
log_file = "logs/sample.log"
output_file = "extracted_logs.csv"

# Regex pattern:
# Date        Time        Level       Message
# 2026-07-09  10:15:32    INFO        User alan logged in
pattern = re.compile(r"(\d{4}-\d{2}-\d{2})\s(\d{2}:\d{2}:\d{2})\s(INFO|ERROR|WARNING)\s(.+)")

# Store extracted rows here
extracted_data = []

# Check if log file exists
if not os.path.exists(log_file):
    print(f"Log file not found: {log_file}")
else:
    with open(log_file, "r") as file:
        for line in file:
            match = pattern.search(line)

            if match:
                date = match.group(1)
                time = match.group(2)
                level = match.group(3)
                message = match.group(4)

                extracted_data.append([date, time, level, message])

    # Write extracted data to CSV
    with open(output_file, "w", newline="") as file:
        writer = csv.writer(file)

        # Header row
        writer.writerow(["date", "time", "level", "message"])

        # Data rows
        writer.writerows(extracted_data)

    print("Log extraction complete!")
    print(f"Rows extracted: {len(extracted_data)}")
    print(f"Saved to: {output_file}")