## Handle command execution timeouts

import sys
import subprocess

if len(sys.argv) != 2:
    sys.stderr.write("Usage: python3 script_name <disk_file_system_path>\n")
    sys.exit(2)

sleep_time = sys.argv[1]

try:
    result = subprocess.run(["sleep", sleep_time], capture_output=True, text=True, check=True, timeout=5)
    print(f"Command executed successfully.")
    sys.exit(0)
except subprocess.TimeoutExpired as e:
    sys.stderr.write("ERROR: Command execution exceeded 5 seconds.\n")
    sys.exit(3)
except subprocess.CalledProcessError as e:
    sys.stderr.write(e.stderr)
    sys.stderr.write(f"Return code: {e.returncode}\n")
    sys.exit(1)
except FileNotFoundError:
    sys.stderr.write("ERROR: sleep is not found\n")
    sys.exit(1)


