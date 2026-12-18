### Find files recursively using rglob()
import sys
from pathlib import Path

total_log_files = 0
total_log_size = 0

if len(sys.argv) != 2:
    sys.stderr.write("Udage: python3 script_name <argument>\n")
    sys.exit(2)

directory_path = sys.argv[1]
path = Path(directory_path)

if not path.exists():
    sys.stderr.write("ERROR: Supplied path does not exist.\n")
    sys.exit(1)

if not path.is_dir():
    sys.stderr.write("ERROR: Provided path is not a Directory\n")
    sys.exit(1)


try:

    for file in path.rglob("*.log"):
        if file.is_file():
            # print(file)
            file_size_mb = file.stat().st_size / (1024 * 1024)
            file_path = file.absolute()

            print(f"{file_path} : {file_size_mb:.2f} MB")
            total_log_files += 1 
            total_log_size += file_size_mb 

except OSError as e:
    sys.stderr.write(f"ERROR: {e}\n")
    sys.exit(1)


print(f"Execution Summary:")
print(f"Total log files: {total_log_files}")
print(f"Total log size: {total_log_size:.2f} MB")