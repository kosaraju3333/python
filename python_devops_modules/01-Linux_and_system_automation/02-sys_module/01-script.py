### Accept deployment arguments

import sys

# Validate argument count
if len(sys.argv) != 4:
    raise ValueError("Usage: python3 deploy.py <application_name> <environment> <app_version>")
    sys.exit(1)


# Extract arguments
application_name = sys.argv[1]
env = sys.argv[2]
app_version = sys.argv[3]

# Validate environment
if env not in ["dev", "staging", "prod"]:
    raise ValueError("Invalid environment. Allowed: dev, staging, prod")
    sys.exit(1)


print(f"Application: {application_name}")
print(f"Environment: {env}")
print(f"Version: {app_version}")

print("Deployment validation: SUCCESS")

sys.exit(0)