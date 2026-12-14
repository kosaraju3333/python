#!/usr/bin/python3

# import os

# current_directory = os.getcwd()
# print(current_directory)

# dirs_count = 0
# files_count = 0
# total_size = 0

# for root, dirs, files in os.walk(current_directory):

#     dirs_count = dirs_count + len(dirs)

#     for file in files:
#         path = os.path.join(root, file)

#         if os.path.isfile(path):
#             files_count = files_count + 1
#             total_size += os.path.getsize(path) 


# print(f"Total directories: {dirs_count}")
# print(f"Total files: {files_count}")
# print(f"Total size : {total_size}")


###############################################


import os

scan_dir_path = os.getenv("SCAN_DIRECTORY")
max_file_size = os.getenv("MAX_FILE_SIZE_MB")

total_dirs = 0
toatl_files = 0
toatl_files_size = 0
large_file_count = 0

# Validate environment variables
if not (scan_dir_path is not None and max_file_size is not None):
    raise ValueError("Required environment variables are missing or empty")

max_file_size = int(max_file_size)


# Validate directory
if  not os.path.isdir(scan_dir_path):
    raise ValueError(f"Invalid directory: {scan_dir_path}")

for root, dirs, files in os.walk(scan_dir_path):

        total_dirs += len(dirs)

        for file in files:

            path = os.path.join(root, file)

            if os.path.isfile(path):
                toatl_files += 1

                file_size = os.path.getsize(path)

                toatl_files_size = toatl_files_size + file_size

                file_size_mb = file_size / (1024**2)

                if file_size_mb > max_file_size:
                    large_file_count += 1
                    print(f"{path}: {file_size_mb}")


toatl_files_size_mb = toatl_files_size / (1024**2)

print("\nSummary:")
print("-" * 30)

print(f"Total directories: {total_dirs}")
print(f"Total files: {toatl_files}")
print(f"Total size: {toatl_files_size_mb} MiB")
print(f"Large File Count: {large_file_count}")











# ### To get Curent working directory.
# current_directory = os.getcwd()
# print(current_directory)

# ### To list the directory.
# files = os.listdir(current_directory)
# print(files)


# ### To Create a Directory
# os.mkdir("os.getcwd/test999") 



