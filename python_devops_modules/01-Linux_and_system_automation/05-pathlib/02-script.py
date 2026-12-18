### Validate files and directories

import sys

from pathlib import Path

if len(sys.argv) != 2:
    sys.stderr.write("Udage: python3 script_name <argument>\n")
    sys.exit(2)

file_path = sys.argv[1]
path = Path(file_path)

try:

    if not path.exists():
        sys.stderr.write("ERROR: Supplied path does not exist.\n")
        sys.exit(1)

    print(f"Path exists: {path.exists()}")

    if path.is_file():

        file_size_mb = path.stat().st_size / (1024 * 1024)

        print("Path type: File")
        print(f"File name: {path.name}")
        print(f"File size: {file_size_mb:.2f} MB")

    elif path.is_dir():

        print("Path type: Directory")
        print(f"Directory name: {path.name}")

    else:
        sys.stderr.write("ERROR: Unsupported path type.\n")
        sys.exit(1)

except OSError as e:
    sys.stderr.write(f"ERROR: {e}\n")
    sys.exit(1)

sys.exit(0)