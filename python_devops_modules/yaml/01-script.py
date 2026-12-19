## Read Kubernetes Deployment YAML
import sys
import yaml
from pathlib import Path

if len(sys.argv) != 2:
    sys.stderr.write(
        "Usage: python3 read_deployment.py <yaml_file>\n"
    )
    sys.exit(2)

file_path = Path(sys.argv[1])

try:

    if not file_path.is_file():
        sys.stderr.write("ERROR: Invalid file path.\n")
        sys.exit(1)

    with file_path.open("r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    print(f"API version: {config['apiVersion']}")
    print(f"Resource kind: {config['kind']}")
    print(f"Deployment name: {config['metadata']['name']}")
    print(f"Namespace: {config['metadata'].get('namespace', 'default')}")
    print(f"Replicas: {config['spec'].get('replicas', 1)}")

    containers = config["spec"]["template"]["spec"]["containers"]

    for container in containers:

        print(f"\nContainer name: {container['name']}")
        print(f"Container image: {container['image']}")

        for port in container.get("ports", []):
            print(f"Container port: {port['containerPort']}")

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