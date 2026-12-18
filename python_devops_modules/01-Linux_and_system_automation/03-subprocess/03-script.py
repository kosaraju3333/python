## Check Linux service status

import sys
import subprocess

# Validate argument count
if  len(sys.argv) != 2:
    sys.stderr.write("Usage: python3 script_name <service_name>\n")
    sys.exit(2)

service_name = sys.argv[1]


try:
    result = subprocess.run(["systemctl", "is-active", service_name], capture_output=True, text=True)

    service_status = result.stdout.strip()

    if result.returncode == 0:
        print(f"Service: {service_name}")
        print(f"Status: {service_status}")
        print("Service is running successfully.")
        sys.exit(0)
    else:
        sys.stderr.write(f"Status: {service_status or 'unknown'}\n")
        sys.stderr.write("ERROR: Service is not running or status check failed.\n")

        if result.stderr:
            sys.stderr.write(result.stderr)

        sys.exit(1)
           

except FileNotFoundError:
    sys.stderr.write("ERROR: systemctl command not found\n")
    sys.exit(1)
