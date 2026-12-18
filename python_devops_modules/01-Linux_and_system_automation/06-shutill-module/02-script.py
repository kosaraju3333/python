### Copy an entire directory

import sys
import shutil
from pathlib import Path

if len(sys.argv) != 3:
    sys.stderr.write("Usage: python script_namme <sorce_argument> <destination_argument>\n")
    sys.exit(2)

source_dir_path = Path(sys.argv[1])
destination_dir_path = Path(sys.argv[2])

bkp_path = destination_dir_path/source_dir_path.name
# print(bkp_path)

try:
    if  not (source_dir_path.is_dir() and destination_dir_path.is_dir()):
        sys.stderr.write("ERROR: Invalid source or destination directory.\n")
        sys.exit(1)

    if  bkp_path.exists():
        sys.stderr.write("ERROR: Destination Directory is already exists.\n")
        sys.exit(1)

    shutil.copytree(source_dir_path, bkp_path)

    print(f"Source directory: {source_dir_path}")
    print(f"Backup directory: {bkp_path}")
    print("Directory copied successfully.")

    sys.exit(0)
    

except OSError as e:
    sys.stderr.write(f"ERROR: {e}\n")
    sys.exit(1)
