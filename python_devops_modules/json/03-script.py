import sys
import json
from pathlib import Path

if len(sys.argv) != 2:
    sys.stderr.write("Usage: python3 update_config.py <config_path>\n")
    sys.exit(2)

file_path = Path(sys.argv[1])

try:

    if not file_path.is_file():
        sys.stderr.write("ERROR: Invalid file path.\n")
        sys.exit(1)

    # Read JSON configuration
    with file_path.open("r", encoding="utf-8") as file:
        config = json.load(file)

    # Update configuration values
    config["environment"] = "prod"
    config["replicas"] = 3
    config["debug"] = False
    config["database"]["host"] = "mysql-prod.internal"

    # Write updated configuration
    with file_path.open("w", encoding="utf-8") as file:
        json.dump(config, file, indent=4)
        file.write("\n")

    print("Configuration updated successfully.")
    print(f"Configuration file: {file_path.absolute()}")

except json.JSONDecodeError as e:
    sys.stderr.write(f"ERROR: Invalid JSON: {e}\n")
    sys.exit(1)

except KeyError as e:
    sys.stderr.write(f"ERROR: Missing configuration key: {e}\n")
    sys.exit(1)

except OSError as e:
    sys.stderr.write(f"ERROR: {e}\n")
    sys.exit(1)

sys.exit(0)