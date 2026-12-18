### Exclude specific directories during recursive scanning
import os

scan_dir = os.getenv("SCAN_DIRECTORY")

skip_dirs = [".git", ".github", "__pycache__", "venv", "node_modules"]

total_files = 0
total_dirs = 0

# Validate environment variable
if not scan_dir:
    raise ValueError("SCAN_DIRECTORY environment variable is missing")

# Validate directory
if not os.path.isdir(scan_dir):
    raise ValueError(f"{scan_dir} is not a directory")

for root, dirs, files in os.walk(scan_dir):

    # Exclude unwanted directories
    dirs[:] = [d for d in dirs if d not in skip_dirs]

    ######### or #############
     # Exclude unwanted directories
        # for d in dirs:
        #     if d not in skip_dirs:
        #         keep_dir.append(d)
        # dirs[:] = keep_dir

    total_dirs += len(dirs)

    for file in files:

        file_path = os.path.join(root, file)

        print(file_path)

        total_files += 1

print(f"Total files: {total_files}")
print(f"Total directories: {total_dirs}")