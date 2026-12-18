### Move log files between directories

import sys
import shutil
from pathlib import Path

total_moved_files = 0
total_skipped_files = 0

if len(sys.argv) != 3:
    sys.stderr.write("Usage: python script_namme <sorce_argument> <destination_argument>\n")
    sys.exit(2)

source_dir_path = Path(sys.argv[1])
destination_dir_path = Path(sys.argv[2])

try:
     

    if  not (source_dir_path.is_dir() and destination_dir_path.is_dir()):
            sys.stderr.write("ERROR: Invalid source or destination directory.\n")
            sys.exit(1)

    for file in source_dir_path.glob("*.log"):

        if file.is_file():

            destination_file = destination_dir_path/file.name

            if destination_file.exists() or destination_file.is_symlink():
                print(f"Skipped: {file.name}")
                total_skipped_files += 1
                continue

            shutil.move(file, destination_file)
            total_moved_files += 1   

            print(f"Moved: {file}")  

except OSError as e:
    sys.stderr.write(f"ERROR: {e}\n")
    sys.exit(1)
    
    
print("\nExecution Summary:")
print(f"Total moved files: {total_moved_files}")
print(f"Total skipped files: {total_skipped_files}")

sys.exit(0)
            





    
