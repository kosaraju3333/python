## Execute a Linux command

import sys
import subprocess


result = subprocess.run(["df", "-h"])

if result.returncode == 0:
    print("Command executed Successfully")
else:
    sys.stderr.write("ERROR: Command Not executed Successfully\n")
    sys.exit(1)

