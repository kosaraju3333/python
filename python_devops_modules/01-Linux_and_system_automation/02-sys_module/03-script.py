### Standard output and standard error

import sys

# Validate envinorment 
if len(sys.argv) != 2:
    sys.stderr.write("Usage: python3 deploy.py <application_status>\n")
    sys.exit(2)

app_status = sys.argv[1]

# Validate application status
if app_status not in ["running", "stopped", "failed"]:
    sys.stderr.write("Invalid Application Status. Allowed: running, stopped, failed\n")
    sys.exit(2)

# Validate application health
if app_status == "running":
    sys.stdout.write("Application is running successfully\n")
    sys.exit(0)
else:
    sys.stderr.write(f"ERROR: Application is {app_status}\n")
    sys.exit(1)
    