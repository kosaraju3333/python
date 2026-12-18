### Check disk usage and available space

import sys
import shutil
from pathlib import Path

DISK_USAGE_THRESHOLD = 80

if len(sys.argv) != 2:
    sys.stderr.write("Usage: python3 disk_monitor.py <directory_path>\n")
    sys.exit(2)

path = Path(sys.argv[1])

try:

    if not path.is_dir():
        sys.stderr.write("ERROR: Invalid directory path.\n")
        sys.exit(1)

    disk_info = shutil.disk_usage(path)

    print(disk_info)

    total_gb = disk_info.total / (1024 **3)
    used_gb = disk_info.used / (1024 ** 3)
    free_gb = disk_info.free / (1024 ** 3)

    used_percentage = (disk_info.used / disk_info.total) * 100

    print(f"Filesystem path: {path}")
    print(f"Total disk space: {total_gb:.2f} GB")
    print(f"Used disk space: {used_gb:.2f} GB")
    print(f"Free disk space: {free_gb:.2f} GB")
    print(f"Disk utilization: {used_percentage:.2f}%")

    if used_percentage >= DISK_USAGE_THRESHOLD:
        sys.stderr.write("WARNING: Disk utilization threshold reached.\n")
        sys.exit(1)

    print("Disk utilization is normal.")

except OSError as e:
    sys.stderr.write(f"ERROR: {e}\n")
    sys.exit(1)

############################
import sys
import psutil

DISK_USAGE_THRESHOLD = 80

threshold_reached = False
scan_failed = False

for disk in psutil.disk_partitions():

    try:

        disk_info = psutil.disk_usage(disk.mountpoint)

        total_gb = disk_info.total / (1024 ** 3)
        used_gb = disk_info.used / (1024 ** 3)
        free_gb = disk_info.free / (1024 ** 3)

        usage_percentage = disk_info.percent

        print(f"Disk name: {disk.device}")
        print(f"Mount point: {disk.mountpoint}")
        print(f"Filesystem type: {disk.fstype}")
        print(f"Total disk space: {total_gb:.2f} GiB")
        print(f"Used disk space: {used_gb:.2f} GiB")
        print(f"Free disk space: {free_gb:.2f} GiB")
        print(f"Disk utilization: {usage_percentage}%")

        if usage_percentage >= DISK_USAGE_THRESHOLD:
            print("WARNING: Disk utilization threshold reached.")
            threshold_reached = True
        else:
            print("Status: Healthy")

        print("-" * 50)

    except OSError as e:
        sys.stderr.write(f"ERROR: {disk.device}: {e}\n")
        scan_failed = True
        continue

if threshold_reached or scan_failed:
    sys.exit(1)

sys.exit(0)