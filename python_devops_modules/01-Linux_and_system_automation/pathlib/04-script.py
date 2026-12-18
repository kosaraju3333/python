####
import sys
from pathlib import Path

if len(sys.argv) != 2:
    sys.stderr.write("Udage: python3 script_name <argument>\n")
    sys.exit(2)

path = Path(sys.argv[1])

try:
    if not path.exists():
        sys.stderr.write("ERROR: Supplied File does not exist.\n")
        sys.exit(1)

    if not path.is_file():
        sys.stderr.write("ERROR: Provided path is not a file\n")
        sys.exit(1)

    # Read the configuration file
    content = path.read_text(encoding="utf-8")

    # Update configuration values
    content = content.replace("APP_ENV=dev", "APP_ENV=prod")
    content = content.replace("LOG_LEVEL=DEBUG", "LOG_LEVEL=INFO")

    # Write updated content
    path.write_text(content, encoding="utf-8")

    print("Configuration file updated successfully.")

except OSError as e:
    sys.stderr.write(f"ERROR: {e}\n")
    sys.exit(1)

sys.exit(0)