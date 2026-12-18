### Service health check and automatic restart

import sys
import subprocess

if len(sys.argv) != 2:
    sys.stderr.write("Usage: python3 script_name <disk_file_system_path>\n")
    sys.exit(2)

service_name = sys.argv[1]

def check_service(service_name):
    result = subprocess.run(
        ["systemctl", "is-active", service_name],
        capture_output=True,
        text=True,
        timeout=30
    )

    service_status = result.stdout.strip()

    if result.returncode == 0 and service_status == "active":
        return True

    elif result.returncode == 3 and service_status in ["inactive", "failed"]:
        return False

    else:
        sys.stderr.write(result.stderr)
        sys.stderr.write(f"ERROR: Unexpected service status: {service_status}\n")
        sys.exit(1)


def restart_service(service_name):
    result = subprocess.run(
            ["systemctl", "restart", service_name],
            capture_output=True,
            text=True,
            timeout=30)

    if result.returncode != 0:
        sys.stderr.write(result.stderr)
        return False

    return True

try:

    print(f"Checking service: {service_name}")

    if check_service(service_name):
        print("Service is running successfully.")
        sys.exit(0)

    else:
        print("WARNING: Service is not running.")
        print(f"Attempting to restart {service_name}...")

        if restart_service(service_name):

            print("Service restarted successfully.")
            print("Verifying service status...")

            if check_service(service_name):
                print("Service is running successfully.")
                sys.exit(0)

            else:
                sys.stderr.write("ERROR: Service is still inactive.\n")
                sys.exit(1)

        else:
            sys.stderr.write(f"ERROR: Failed to restart {service_name}.\n")
            sys.exit(1)

    
except subprocess.TimeoutExpired:
    sys.stderr.write("ERROR: Command execution timed out.\n")
    sys.exit(3)

except FileNotFoundError:
    sys.stderr.write("ERROR: systemctl executable not found.\n")
    sys.exit(1)



if check_service(service_name):
    print(f"Checking service: {service_name}")
    sys.stdout.write("Service is running successfully.")
    sys.exit(0)
else:
    print(f"Checking service: {service_name}")
    print("Attempting to restart nginx...")
    restart_service(service_name)

    if check_service(service_name):
        print("Service is running successfully.")
        sys.exit(0)
    else:
        print("Service is not running.")
        sys.exit(1)












