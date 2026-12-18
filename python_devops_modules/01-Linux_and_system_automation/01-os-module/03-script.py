### Recursive directory scanning

import os

scan_dir = os.getenv("SCAN_DIRECTORY")

total_files_count = 0
total_dir_count = 0
total_size = 0

## Validate Env var
if not scan_dir:
    raise ValueError("Scan_dir env is missing......")

if not os.path.isdir(scan_dir):
    raise ValueError("scan_dir is not a Directory........")

for root, dirs, files in os.walk(scan_dir):

    # for dir in dirs:
    #        total_dir_count += 1

    total_dir_count += len(dirs)
    total_files_count += len(files)


    for file in files:
         
         file_path = os.path.join(root, file)

         file_size_mb = os.path.getsize(file_path)/(1024 * 1024)

         total_size += file_size_mb

print(f"Total files: {total_files_count}")
print(f"Total directories: {total_dir_count}")
print(f"Total size: {total_size:.2f} MB")

    