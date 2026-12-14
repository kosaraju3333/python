import os
import time
import shutil

file_count = 0
total_size = 0
failed_files = 0
skipped_files = 0

timestamp = time.strftime("%Y%m%d_%H%M%S")

source_directory = os.getenv("SOURCE_DIRECTORY")
backup_directory = os.getenv("BACKUP_DIRECTORY")


skip_dirs = [".git", ".github", "__pycache__"]

###### Validate both environment variables. ######
if (source_directory is None or backup_directory is None):
    raise ValueError("Envinorment Vars are missing......")

backup_path = os.path.join(backup_directory, timestamp)



###### Check whether the source directory exists. ######
if not os.path.isdir(source_directory):
    raise ValueError("source_directory is not a Directory.....")


if not os.path.isdir(backup_path):
    print(f"Creating Backup Directory {backup_path}.....")
    os.makedirs(backup_path)


for root, dirs, files in os.walk(source_directory):

    keep_dir = []

    # Exclude unwanted directories
    for d in dirs:
        if d not in skip_dirs:
            keep_dir.append(d)
    dirs[:] = keep_dir
    # print(dirs)
   

    for file in files:

        file_path = os.path.join(root, file)


         # Exclude log files
        if file.endswith(".log"):
            continue

        if os.path.islink(file_path):
            continue

        relative_path = os.path.relpath(file_path, source_directory)
        destination_path = os.path.join(backup_path, relative_path)

        # print(destination_path)

        try:


            os.makedirs(
                os.path.dirname(destination_path),
                exist_ok=True
            )
            file_size = os.path.getsize(file_path)

            shutil.copy2(file_path, destination_path)

            file_count += 1
            total_size += file_size
        
        except OSError as error:
            failed_files += 1
            print(f"Backup failed: {file_path}: {error}")




##########################################
import os
import time
import shutil

file_count = 0
total_size = 0
skipped_files = 0
failed_files = 0
failed_dirs = []

skip_dirs = [".git", ".github", "__pycache__"]

timestamp = time.strftime("%Y%m%d_%H%M%S")

source_directory = os.getenv("SOURCE_DIRECTORY")
backup_directory = os.getenv("BACKUP_DIRECTORY")

# Validate environment variables
if not source_directory or not backup_directory:
    raise ValueError("Environment variables are missing")

# Validate source directory
if not os.path.isdir(source_directory):
    raise ValueError("Source directory is not valid")

# Resolve absolute paths
source_directory = os.path.realpath(source_directory)
backup_directory = os.path.realpath(backup_directory)

# Prevent recursive backups
if os.path.commonpath(
    [source_directory, backup_directory]
) == source_directory:
    raise ValueError("Backup directory cannot be inside source directory")

# Create timestamp-based backup directory
backup_path = os.path.join(backup_directory, timestamp)

os.makedirs(backup_path, exist_ok=False)

print(f"Source directory: {source_directory}")
print(f"Backup directory: {backup_path}")
print("Backup started...")
print("-" * 50)


# Handle directory traversal errors
def handle_error(error):
    failed_dirs.append(str(error))
    print(f"Directory scan failed: {error}")


# Recursively scan source directory
for root, dirs, files in os.walk(
    source_directory, onerror=handle_error
):

    keep_dir = []

    # Exclude unwanted directories
    for d in dirs:
        dir_path = os.path.join(root, d)

        if d not in skip_dirs and not os.path.islink(dir_path):
            keep_dir.append(d)

    dirs[:] = keep_dir

    # Create destination directory
    relative_dir = os.path.relpath(root, source_directory)

    destination_dir = os.path.join(backup_path, relative_dir)

    try:
        os.makedirs(destination_dir, exist_ok=True)

    except OSError as error:
        failed_dirs.append(destination_dir)
        print(f"Directory creation failed: {error}")
        dirs[:] = []
        continue

    # Process individual files
    for file in files:

        file_path = os.path.join(root, file)

        # Exclude log files
        if file.endswith(".log"):
            skipped_files += 1
            print(f"Skipped: {file_path}")
            continue

        # Exclude symbolic links
        if os.path.islink(file_path):
            skipped_files += 1
            print(f"Skipped symbolic link: {file_path}")
            continue

        # Construct destination path
        relative_path = os.path.relpath(
            file_path, source_directory
        )

        destination_path = os.path.join(
            backup_path, relative_path
        )

        # Copy file
        try:
            file_size = os.path.getsize(file_path)

            shutil.copy2(file_path, destination_path)

            file_count += 1
            total_size += file_size

            print(f"Copied: {relative_path}")

        except OSError as error:
            failed_files += 1
            print(f"Failed to copy {file_path}: {error}")


# Print backup summary
print("-" * 50)
print("Backup Summary")
print("-" * 50)

print(f"Source directory: {source_directory}")
print(f"Backup directory: {backup_path}")
print(f"Total files backed up: {file_count}")
print(f"Total files skipped: {skipped_files}")
print(f"Total failed files: {failed_files}")
print(f"Total failed directories: {len(failed_dirs)}")
print(f"Total backup size: {total_size / (1024**2):.2f} MB")

print("-" * 50)

if failed_files == 0 and not failed_dirs:
    print("Backup completed successfully")
else:
    print("Backup completed with errors")
    raise SystemExit(1)