## Validate mandatory environment variables

import os

required_env_vars = [
    "DB_HOST",
    "DB_PORT",
    "DB_USER",
    "DB_PASSWORD",
    "APP_ENV"
]

validation_status = True

# Validate mandatory environment variables

for env_var in required_env_vars:

    value = os.getenv(env_var)

    if not value:
        print(f"Missing environment variable: {env_var}")
        validation_status = False

# Validate DB_PORT
db_port = os.getenv("DB_PORT")

if db_port:
    try:
        port = int(db_port)

        if not 1 <= port <= 65535:
            print("Invalid DB_PORT: Must be between 1 and 65535")
            validation_status = False
    except ValueError:
        print("Invalid DB_PORT: Must be an integer")
        validation_status = False

# Validate APP_ENV
app_env = os.getenv("APP_ENV")

if app_env:

    if app_env not in ["dev", "staging", "prod"]:
        print("Invalid APP_ENV: Must be dev, staging or prod")
        validation_status = False


# Final validation status
if validation_status:
    print("Environment validation: SUCCESS")
else:
    raise ValueError("Environment validation: FAILED")
