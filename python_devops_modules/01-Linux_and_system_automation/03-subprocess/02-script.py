## Capture command output

import sys
import subprocess

result = subprocess.run(["hostname"], capture_output=True, text=True)

hostname = result.stdout.strip()

if result.returncode == 0:
    print(f"Server hostname: {hostname}")
else:
    sys.stderr.write("ERROR: Unable to get hostname\n")
    sys.exit(1)

