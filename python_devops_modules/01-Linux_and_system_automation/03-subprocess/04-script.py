## Capture and process stdout and stderr

import sys
import subprocess

if len(sys.argv) != 2:
    sys.stderr.write("Usage: python3 script-name <directory_path>\n")
    sys.exit(2)

dir_path = sys.argv[1]

try:

    result = subprocess.run(["ls", "-l", dir_path], capture_output=True, text=True)
    command_stdout = result.stdout.strip()
    command_stderr = result.stderr.strip()

    if result.returncode == 0:
        sys.stdout.write(f"Command executed successfully.\n")
        print(command_stdout)
        print(f"Return code: {result.returncode}")
        sys.exit(0)
    else:
        sys.stderr.write("ERROR: Command execution failed.\n")
        sys.stderr.write(f"{command_stderr}\n")
        sys.stderr.write(f"Return code: {result.returncode}\n")
        sys.exit(1)


except FileNotFoundError:
    sys.stderr.write("ERROR: ls executable not found\n")
    sys.exit(1)