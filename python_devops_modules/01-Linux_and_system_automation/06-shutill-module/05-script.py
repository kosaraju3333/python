### Create a compressed backup archive

import sys
import time
import shutil
from pathlib import Path

if len(sys.argv) != 3:
    sys.stderr.write(
        "Usage: python3 backup.py <source_directory> <destination_directory>\n"
    )
    sys.exit(2)

source_path = Path(sys.argv[1])
destination_path = Path(sys.argv[2])

try:

    if not (source_path.is_dir() and destination_path.is_dir()):
        sys.stderr.write("ERROR: Invalid source or destination directory.\n")
        sys.exit(1)

    source_path = source_path.resolve()
    destination_path = destination_path.resolve()

    timestamp = time.strftime("%Y%m%d_%H%M%S")

    backup_name = f"{source_path.name}_{timestamp}"

    backup_path = destination_path / backup_name

    expected_archive = destination_path / f"{backup_name}.tar.gz"

    if expected_archive.exists() or expected_archive.is_symlink():
        sys.stderr.write("ERROR: Backup archive already exists.\n")
        sys.exit(1)

    archive_path = shutil.make_archive(
        str(backup_path),
        format="gztar",
        root_dir=source_path.parent,
        base_dir=source_path.name
    )

    archive_path = Path(archive_path)

    archive_size_mb = archive_path.stat().st_size / (1024 * 1024)

    print(f"Source directory: {source_path}")
    print(f"Backup archive: {archive_path}")
    print(f"Backup size: {archive_size_mb:.2f} MB")
    print("Backup created successfully.")

except OSError as e:
    sys.stderr.write(f"ERROR: {e}\n")
    sys.exit(1)

sys.exit(0)