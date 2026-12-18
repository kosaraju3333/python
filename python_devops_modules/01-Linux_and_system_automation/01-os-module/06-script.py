### Delete old log files safely

import os
import time

log_dir = os.getenv("LOG_DIRECTORY")

current_time = time.time()

deleted_files_list = []
deleted_files_size = 0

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
                try:
                    del_file_size = os.path.getsize(file_path)
                    os.remove(file_path)
            
                except OSError as error:
                    print(f"Unable to delete {file_path}: {error}")
                    continue

                deleted_files_list.append(file_path)
                deleted_files_size += del_file_size



deleted_files_size_MB = deleted_files_size/(1024 * 1024)

for f in deleted_files_list:
    print(f"Deleted: {f}")

print(f"Total deleted file: {len(deleted_files_list)}")

print(f"Total old log files: {deleted_files_size_MB} MB")