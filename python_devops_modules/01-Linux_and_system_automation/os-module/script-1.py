### Scenario: You are managing a Linux EC2 server. The disk usage is increasing because of large application log files.

### Write a Python script using the os module to scan the /var/log directory, including all its subdirectories.

import os

directory_path = "/Users/ramakrishnakosaraju/spontansolutions/portal-app"

total_files = 0
total_subdir =0
total_size = 0
larg_files= {}

if not os.path.exists(directory_path):
    raise ValueError("Path is not exists")

if not os.path.isdir(directory_path):
    raise ValueError("This path is Not directory")
    

for root, dirs, files in os.walk(directory_path):

    total_subdir = total_subdir + len(dirs)

    for file in files:
        total_files = total_files + 1

        file_path = os.path.join(root, file)


        try:
            file_size = os.path.getsize(file_path) / (1024**2)
        except OSError as error:
            print(f"Unable to access {file_path}: {error}")
            continue

        total_size = total_size + file_size

        if file_size > 1:
            larg_files[file_path] = file_size

print("Large files:")
print(f"--------------------")
for key, value in larg_files.items():
     value_rounded = round(value, 2)
     print(f"{key} - {value_rounded}MB")
print(f"--------------------")

total_size_rounded = round(total_size, 2)

print(f"Total files: {total_files}")
print(f"Total subdirectories: {total_subdir}")
print(f"Total size: {total_size_rounded} MB")
print(f"Total large files: {len(larg_files)}")

    
