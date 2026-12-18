## check=True and CalledProcessError

import sys
import subprocess

if len(sys.argv) != 2:
    sys.stderr.write("Usage: python3 script_name <disk_file_system_path>\n")
    sys.exit(2)

disk_file_system_path = sys.argv[1]
try: 

    try:
        result = subprocess.run(["df", "-h", disk_file_system_path], capture_output=True, text=True, check=True)
        command_output = result.stdout.strip()
        print(command_output)
        sys.exit(0)
    except subprocess.CalledProcessError as e:
        sys.stderr.write(e.stderr)
        print(f"Return Code: {e.returncode}")
        sys.exit(1)


except FileNotFoundError:
    sys.stderr.write("ERROR: df is not found\n")
    sys.exit(1)