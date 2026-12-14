## Find the largest file recursively

import os

src_directory = os.getenv("SCAN_DIRECTORY")

larget_file_size = -1
large_file_path=None
large_file_name=None


if not src_directory:
    raise ValueError("Env is missing .............")

if not os.path.isdir(src_directory):
    raise ValueError("src directory is not a directory.........")


for root, dirs, files in os.walk(src_directory):

    for file in files:

        file_path = os.path.join(root, file)

        try:
            file_size = os.path.getsize(file_path)
        except OSError as error:
            print("Error") 
            continue 

        if file_size > larget_file_size:
        
            larget_file_size = file_size
            large_file_path = file_path
            large_file_name = file

file_size_MB = os.path.getsize(large_file_path)/(1024 * 1024)

print(f"Largest file: {large_file_name}")        
print(f"File path: {large_file_path}")
print(f"File Size: {file_size_MB:.2f} MB")