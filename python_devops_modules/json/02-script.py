##


import sys
import json
from pathlib import Path

validation_failed = False

required_keys = [
    "app_name",
    "environment",
    "port",
    "replicas",
    "debug"
]

allowed_environments = ["dev", "staging", "prod"]

if len(sys.argv) != 2:
    sys.stderr.write("Usage: python3 validate_config.py <config_path>\n")
    sys.exit(2)

file_path = Path(sys.argv[1])

try:

    if not file_path.is_file():
        sys.stderr.write("ERROR: Invalid file path.\n")
        sys.exit(1)

    with file_path.open("r", encoding="utf-8") as file:
        config = json.load(file)

    for key in required_keys:

        if key not in config:
            sys.stderr.write(f"ERROR: {key} is missing.\n")
            validation_failed = True
            continue

        value = config[key]

        if key == "app_name":
            if not isinstance(value, str) or not value.strip():
                sys.stderr.write("ERROR: Invalid application name.\n")
                validation_failed = True

        elif key == "environment":
            if not isinstance(value, str) or value not in allowed_environments:
                sys.stderr.write("ERROR: Invalid environment.\n")
                validation_failed = True

        elif key == "port":
            if type(value) is not int or not 1 <= value <= 65535:
                sys.stderr.write("ERROR: Invalid application port.\n")
                validation_failed = True

        elif key == "replicas":
            if type(value) is not int or value < 1:
                sys.stderr.write("ERROR: Invalid replica count.\n")
                validation_failed = True

        elif key == "debug":
            if not isinstance(value, bool):
                sys.stderr.write("ERROR: Debug must be a boolean.\n")
                validation_failed = True

    if validation_failed:
        sys.stderr.write("Configuration validation failed.\n")
        sys.exit(1)

    print("Configuration validation successful.")
    print("Application is ready for deployment.")

except json.JSONDecodeError as e:
    sys.stderr.write(f"ERROR: Invalid JSON: {e}\n")
    sys.exit(1)

except OSError as e:
    sys.stderr.write(f"ERROR: {e}\n")
    sys.exit(1)

sys.exit(0)