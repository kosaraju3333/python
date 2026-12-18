## Validate deployment configuration

import sys

required_keys = [
    "APP_NAME",
    "APP_ENV",
    "APP_PORT",
    "DB_HOST",
    "DB_PORT"
]

validation_failed = False
config_dist = {}

for line in sys.stdin:
    l = line.strip()

    if not l:
        continue

    key, value = l.split("=", 1)

    config_dist[key.strip()] = value.strip()

print(config_dist)

# Validate configuration
for required_key in required_keys:

    if required_key not in config_dist:
        sys.stderr.write(f"ERROR: Missing configuration key: {required_key}\n")
        validation_failed = True

    elif not config_dist[required_key]:
        sys.stderr.write(f"ERROR: Empty configuration value: {required_key}\n")
        validation_failed = True

# Evaluate validation result
if validation_failed:
    sys.stderr.write("Configuration validation failed.\n")
    sys.exit(1)

print("All required configuration keys are available.")
print("Configuration validation successful.")
print("Deployment allowed.")