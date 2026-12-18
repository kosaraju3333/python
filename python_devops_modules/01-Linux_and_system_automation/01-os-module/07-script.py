## Find empty directories recursively

import os

log_dir = os.getenv("LOG_DIRECTORY")

total_empty_dirs = 0

if not log_dir:
    raise ValueError("ENV is not set...")


if not os.path.isdir(log_dir):
    raise ValueError("log_dir os not a directory.......")

for root, dirs, files in os.walk(log_dir):
    for d in dirs:

        dir_path = os.path.join(root, d)

        try:
            if not os.listdir(dir_path):
                print(dir_path)
                total_empty_dirs += 1
        except OSError as error:
            print("error")
            continue

print(f"Total empty directories: {total_empty_dirs}")