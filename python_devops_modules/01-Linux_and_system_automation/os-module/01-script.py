## List all log files in a directory

import os

log_files_count = 0

log_dir = os.getenv("LOG_DIRECTORY")

# Validate log_dir
if not log_dir:
    raise ValueError("log dir Envinorment variable is Missing ............")

if not os.path.isdir(log_dir):
    raise ValueError(f"{log_dir} is not a directory ")

for file in os.listdir(log_dir):

    file_path = os.path.join(log_dir, file)
    if file.endswith(".log") and os.path.isfile(file_path):
        print(file)
        log_files_count += 1

print(f"Total log files: {log_files_count}")
    

