#### Find large and old log files

import sys
import time
from pathlib import Path

MAX_FILE_SIZE_MB = 100
RETENTION_DAYS = 7

total_matching_files = 0
total_matching_size = 0

if len(sys.argv) != 2:
    sys.stderr.write("Usage: python3 log_cleanup.py <directory_path>\n")
    sys.exit(2)

path = Path(sys.argv[1])
current_time = time.time()

try:

    if not path.exists():
        sys.stderr.write("ERROR: Directory does not exist.\n")
        sys.exit(1)

    if not path.is_dir():
        sys.stderr.write("ERROR: Provided path is not a directory.\n")
        sys.exit(1)

    for file in path.rglob("*.log"):

        if file.is_file():

            file_info = file.stat()

            file_size_mb = file_info.st_size / (1024 * 1024)

            file_age_days = (current_time - file_info.st_mtime) / 86400

            if file_size_mb > MAX_FILE_SIZE_MB and file_age_days > RETENTION_DAYS:

                print(f"File: {file.absolute()}")
                print(f"Size: {file_size_mb:.2f} MB")
                print(f"Age: {file_age_days:.2f} days\n")

                total_matching_files += 1
                total_matching_size += file_size_mb

except OSError as e:
    sys.stderr.write(f"ERROR: {e}\n")
    sys.exit(1)

print("Execution Summary:")
print(f"Total matching files: {total_matching_files}")
print(f"Total matching size: {total_matching_size:.2f} MB")

sys.exit(0)