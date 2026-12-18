## Find log files older than 7 days using os and time.

import os
import time

log_dir = os.getenv("LOG_DIRECTORY")

current_time = time.time()

file_with_age = {}
total_old_logs = 0

if not log_dir:
    raise ValueError("ENV is not set...")


if not os.path.isdir(log_dir):
    raise ValueError("log_dir os not a directory.......")

for root, dirs, files in os.walk(log_dir):
    for file in files:

        file_path = os.path.join(root, file)
        if file_path.endswith(".log"):

            try: 
            
                modified_time = os.path.getmtime(file_path)

                file_age = current_time - modified_time

                file_age_hours = file_age/3600

            except OSError as error:
                print("Error") 
                continue 

            if file_age_hours > 7:
                file_with_age[file_path]=file_age_hours
                total_old_logs += 1

for key, value in file_with_age.items():
    print(f"{key} - {value:.2f} hours old")

print(f"Total old log files: {total_old_logs}")
