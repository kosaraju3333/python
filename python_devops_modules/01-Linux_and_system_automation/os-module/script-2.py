### You are managing an EC2 server where applications generate log files every day. 
# To prevent disk space issues, you need to automate the cleanup of old log files.
# Write a Python script that:
# 1. Accepts the directory path from an environment variable called LOG_DIRECTORY.
# 2. Accepts the retention period from an environment variable called RETENTION_DAYS.
# 3. Validates both environment variables and the directory path.
# 4. Recursively scans the directory and its subdirectories.
# 5. Identifies only files ending with .log.
# 6. Deletes log files whose last modification time is older than the retention period.
# 7. Calculates the total size of deleted files.
# 8. Handles permission errors without terminating the script.
# 9. Prints a final summary.

import os 
import time

current_time = time.time()

log_directory = os.getenv("LOG_DIRECTORY")
retention_days = os.getenv("RETENTION_DAYS")
retention_hours = os.getenv("RETENTION_Hours")
retention_min = os.getenv("RETENTION_min")

total_files = 0
total_log_files = 0
deleted_logs_info = {}
total_files_deleted = 0
deleted_files_size = 0



if  (log_directory is None or retention_days is None):
    raise ValueError("Envinorment Vars are missing")

if not os.path.isdir(log_directory):
    raise ValueError("log_directory env is not directory")

for root, dirs, files in os.walk(log_directory):

    for file in files:
        total_files =  total_files + 1

        if file.endswith(".log"):
            file_path = os.path.join(root, file)
            total_log_files = total_log_files + 1

            try:
                file_age_min = (time.time() - os.path.getmtime(file_path)) / 60
                file_age_days = (time.time() - os.path.getmtime(file_path)) / 86400
                file_age_hours = (time.time() - os.path.getmtime(file_path)) / 3600


                file_size = os.path.getsize(file_path)/(1024**2)

                file_size_rounded = round(file_size, 2)

                if file_age_min > int(retention_min):
                    os.remove(file_path)
                    deleted_logs_info[file_path] = file_size_rounded
                    total_files_deleted = total_files_deleted + 1
                    deleted_files_size = deleted_files_size + file_size
            except OSError as error:
                print(f"Failed to process {file_path}: {error}")
                continue


print(f"Scanning directory: {log_directory}")
print(f"Retention period: {int(retention_days)} days")

print("Deleted files:")
print("-----------------------------------------")
for key, value in deleted_logs_info.items():
    print(f"{key} - {int(file_age_min)} min - {value} MB")
print("-----------------------------------------")

print(f"Total files scanned: {total_files}")
print(f"Total log files found: {total_log_files}")
print(f"Total files deleted: {total_files_deleted}")
print(f"Total size of deleted files: {deleted_files_size} MB")