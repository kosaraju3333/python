### Python version validation

import sys

major = sys.version_info.major
minor = sys.version_info.minor
patch = sys.version_info.micro

python_current_version = f"{major}.{minor}.{patch}"

if (major, minor) < (3, 10):
    print(f"Current Python version: {python_current_version}")
    sys.stderr.write("ERROR: Python 3.10 or higher is required.")
    sys.exit(1)
else:
    print(f"Current Python version: {python_current_version}")
    print(f"Python version is compatible.")
    print(f"Deployment allowed.")
    sys.exit(0)



# print(f"Current Python version: {python_current_version}")
