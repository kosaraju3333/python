#### Update Kubernetes Deployment YAML
import sys
import yaml
from pathlib import Path

container_found = False

if len(sys.argv) != 5:
    sys.stderr.write(
        "Usage: python3 update_deployment.py "
        "<yaml_file> <container_name> <new_image> <replicas>\n"
    )
    sys.exit(2)

file_path = Path(sys.argv[1])
container_name = sys.argv[2]
new_image = sys.argv[3]

try:

    # Validate replica count
    replicas = int(sys.argv[4])

    if replicas < 1:
        sys.stderr.write("ERROR: Replicas must be greater than zero.\n")
        sys.exit(2)

    # Validate file path
    if not file_path.is_file():
        sys.stderr.write("ERROR: Invalid file path.\n")
        sys.exit(1)

    # Read YAML configuration
    with file_path.open("r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    old_replicas = config["spec"].get("replicas", 1)

    containers = config["spec"]["template"]["spec"]["containers"]

    # Find and update matching container
    for container in containers:

        if container["name"] == container_name:

            old_image = container["image"]
            container["image"] = new_image

            container_found = True
            break

    if not container_found:
        sys.stderr.write(f"ERROR: Container {container_name} not found.\n")
        sys.exit(1)

    # Update replica count
    config["spec"]["replicas"] = replicas

    # Write updated YAML
    with file_path.open("w", encoding="utf-8") as file:
        yaml.safe_dump(config, file, sort_keys=False)

    print(f"Container found: {container_name}")
    print(f"Old image: {old_image}")
    print(f"New image: {new_image}")
    print(f"Old replica count: {old_replicas}")
    print(f"New replica count: {replicas}")
    print("Deployment YAML updated successfully.")

except ValueError:
    sys.stderr.write("ERROR: Replica count must be an integer.\n")
    sys.exit(2)

except yaml.YAMLError as e:
    sys.stderr.write(f"ERROR: Invalid YAML: {e}\n")
    sys.exit(1)

except KeyError as e:
    sys.stderr.write(f"ERROR: Missing configuration key: {e}\n")
    sys.exit(1)

except OSError as e:
    sys.stderr.write(f"ERROR: {e}\n")
    sys.exit(1)

sys.exit(0)