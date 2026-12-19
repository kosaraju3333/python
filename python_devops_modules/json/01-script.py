### Read a JSON configuration file

import sys
import json
from pathlib import Path

if len(sys.argv) != 2:
    sys.stderr.write("Usage: python3 script_name <config path>\n")
    sys.exit(1)

file_path = Path(sys.argv[1])


try:

    if not file_path.is_file():
        sys.stderr.write("ERROR: Invalid file path.\n")
        sys.exit(1)

    with file_path.open("r", encoding="utf-8") as file:
        config = json.load(file)
        print(f"Application name: {config["app_name"]}")
        print(f"Environment: {config["environment"]}")
        print(f"Application port: {config["port"]}")
        print(f"Replicas: {config["replicas"]}")
        print(f"Debug enabled: {config["debug"]}")
        print(f"Database host: {config["database"]["host"]}")
        print(f"Database port: {config["database"]["port"]}")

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

