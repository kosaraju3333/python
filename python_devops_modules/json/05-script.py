###
import sys
import json
import time
from pathlib import Path

total_instances = 0
running_instances = 0
stopped_instances = 0
other_instances = 0

instance_details = []

if len(sys.argv) != 3:
    sys.stderr.write(
        "Usage: python3 ec2_report.py <input_file> <output_file>\n"
    )
    sys.exit(2)

input_path = Path(sys.argv[1])
output_path = Path(sys.argv[2])

try:

    if not input_path.is_file():
        sys.stderr.write("ERROR: Invalid input file path.\n")
        sys.exit(1)

    # Read AWS JSON response
    with input_path.open("r", encoding="utf-8") as file:
        config = json.load(file)

    # Extract instance details
    for reservation in config["Reservations"]:

        for instance in reservation["Instances"]:

            total_instances += 1

            state = instance["State"]["Name"]

            if state == "running":
                running_instances += 1

            elif state == "stopped":
                stopped_instances += 1

            else:
                other_instances += 1

            instance_details.append({
                "instance_id": instance["InstanceId"],
                "instance_type": instance["InstanceType"],
                "state": state,
                "private_ip": instance.get("PrivateIpAddress", "N/A"),
                "public_ip": instance.get("PublicIpAddress", "N/A")
            })

    # Generate timestamp
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")

    # Construct report
    report = {
        "generated_at": timestamp,
        "summary": {
            "total_instances": total_instances,
            "running_instances": running_instances,
            "stopped_instances": stopped_instances,
            "other_instances": other_instances
        },
        "instances": instance_details
    }

    # Write JSON report
    with output_path.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)
        file.write("\n")

    print("EC2 inventory report generated successfully.")
    print(f"Report path: {output_path.absolute()}")
    print(f"Total instances: {total_instances}")
    print(f"Running instances: {running_instances}")
    print(f"Stopped instances: {stopped_instances}")
    print(f"Other instances: {other_instances}")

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