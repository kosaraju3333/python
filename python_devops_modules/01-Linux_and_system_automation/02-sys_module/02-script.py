## Validate deployment environment and return exit codes

import sys

if len(sys.argv) != 3:
    print("Usage: python3 deploy.py <environment> <approval_status>")
    sys.exit(2)

env = sys.argv[1]
approval_status = sys.argv[2] 


# Validate environment
if env not in ["dev", "staging", "prod"]:
    print("Invalid environment. Allowed: dev, staging, prod")
    sys.exit(2)

# Validate approval status
if approval_status not in ["approved", "pending"]:
    print("Invalid approval status. Allowed: approved, pending")
    sys.exit(2)


# Validate production approval
if env == "prod" and approval_status != "approved":
    print("Production approval missing")
    sys.exit(1)


# Allow deployment
print(f"Deployment allowed for {env}")
sys.exit(0)