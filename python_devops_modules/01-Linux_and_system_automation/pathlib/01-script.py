### Extract file path information

import os
import sys

from pathlib import Path

if len(sys.argv) != 2:
    sys.stdout.write("Usage: python3 script_name <argument>\n")
    sys.exit(2)

file_path = sys.argv[1]

path = Path(file_path)

print(f"File path: {file_path}")
print(f"File name: {path.name}")
print(f"File stem: {path.stem}")
print(f"File extension: {path.suffix}")
print(f"File extensions: {path.suffixes}")
print(f"Parent directory: {path.parent}")
print(f"Is absolute path: {path.is_absolute()}")
