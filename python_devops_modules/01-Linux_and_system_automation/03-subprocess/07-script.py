## shell=True vs shell=False

import sys
import subprocess

try:
    result = subprocess.run("ps -ef | wc -l", shell=True, text=True, capture_output=True, check=True)
    command_output = int(result.stdout.strip())
    total_process = command_output - 1
    print(f"Total running processes: {total_process}")
    sys.exit(0)
except subprocess.CalledProcessError as e:
    sys.stderr.write(e.stderr)
    sys.stderr.write(f"Return code: {e.returncode}\n")
    sys.exit(1)