### Copy a configuration file

import sys
import shutil
from pathlib import Path

if len(sys.argv) != 3:
    sys.stderr.write("Usage: python script_namme <sorce_argument> <destination_argument>\n")
    sys.exit(2)

source_file_path = sys.argv[1]
destination_path = sys.argv[2]

source_path = Path(source_file_path)
dest_path = Path(destination_path)


if not (source_path.exists() and source_path.is_file()):
    sys.stderr.write("ERROR: Either sorce path is not valid or the source path is not a file")
    sys.exit(1)

if not dest_path.is_dir():
    sys.stderr.write("ERROR: Invalid destination directory.\n")
    sys.exit(1)

file_name = source_path.name
dest_file = Path(dest_path/file_name)

try:

    if not dest_file.is_file():
        shutil.copy2(source_path, destination_path)
        print(f"Source file: {file_name}")
        print(f"Destination file: {dest_file.name}")
        print("File copied successfully.")
        sys.exit(0)
    else:
        sys.stderr.write("File already present in a destination path\n")
        sys.exit(1)

except OSError as e:
    sys.stderr.write(f"ERROR: {e}\n")
    sys.exit(1)






# if file_name in dest_path.iterdir():
#     print("exixts")
# else:
#     print("not exists")

# if file_name in dest_path.glob():
#     print("exists")
# else:
#     print("not exists")