###

import sys
import json
from pathlib import Path

total_instances = 0
running_instances = 0
stopped_instances = 0

if len(sys.argv) != 2:
    sys.stderr.write("Usage: python3 ec2_inventory.py <json_file>\n")
    sys.exit(2)

file_path = Path(sys.argv[1])

try:

    if not file_path.is_file():
        sys.stderr.write("ERROR: Invalid file path.\n")
        sys.exit(1)

    with file_path.open("r", encoding="utf-8") as file:
        config = json.load(file)

    for reservation in config["Reservations"]:

        for instance in reservation["Instances"]:

            total_instances += 1

            state = instance["State"]["Name"]

            if state == "running":

                running_instances += 1

                print(f"Instance ID: {instance['InstanceId']}")
                print(f"Instance type: {instance['InstanceType']}")
                print(f"State: {state}")
                print(f"Private IP: {instance.get('PrivateIpAddress', 'N/A')}")
                print(f"Public IP: {instance.get('PublicIpAddress', 'N/A')}")
                print("-" * 40)

            elif state == "stopped":
                stopped_instances += 1

    print(f"\nTotal instances: {total_instances}")
    print(f"Running instances: {running_instances}")
    print(f"Stopped instances: {stopped_instances}")

except json.JSONDecodeError as e:
    sys.stderr.write(f"ERROR: Invalid JSON: {e}\n")
    sys.exit(1)

except KeyError as e:
    sys.stderr.write(f"ERROR: Missing key: {e}\n")
    sys.exit(1)

except OSError as e:
    sys.stderr.write(f"ERROR: {e}\n")
    sys.exit(1)

sys.exit(0)