### Find files larger than 100 MB
import os 

scan_dir = os.getenv("SCAN_DIRECTORY")

large_files_count = 0

### Validate env
if not scan_dir:
    raise ValueError("Scan_dir env is missing......")

if not os.path.isdir(scan_dir):
    raise ValueError("scan_dir is not a Directory........")

for file in os.listdir(scan_dir):

    file_path = os.path.join(scan_dir, file)

    file_size_MB = os.path.getsize(file_path)/(1024 * 1024)

    if os.path.isfile(file_path):

        # print(file_path)
        file_size_MB = os.path.getsize(file_path)/(1024 * 1024)


        if file_size_MB > 100:
            print(f"{file}: {file_size_MB:.2f} MB")

            large_files_count += 1

print(f"Total large files: {large_files_count}")
