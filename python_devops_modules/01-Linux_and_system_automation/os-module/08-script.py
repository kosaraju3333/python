### Validate application directory structure

import os

app_dir = os.getenv("APP_DIRECTORY")

required_dirs = ["dist", "public", "src", "logs"]
required_files = ["Jenkinsfile", "package.json", "Dockerfile"]

validation_status = True


if not app_dir:
    raise ValueError("ENV is not set...")

if not os.path.isdir(app_dir):
    raise ValueError("app_dir is not a directory.......")

# Validate required directories
for directory in required_dirs:

    dir_path = os.path.join(app_dir, directory)

    if not os.path.isdir(dir_path):
        print(f"Missing directory: {directory}")
        validation_status = False


# Validate required files
for file in required_files:

    file_path = os.path.join(app_dir, file)

    if not os.path.isfile(file_path):
        print(f"Missing file: {file}")
        validation_status = False


# Final validation status
if validation_status:
    print("Application validation: SUCCESS")
else:
    print("Application validation: FAILED")