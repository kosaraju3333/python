#!/usr/bin/python3

from pathlib import Path

path = Path("/var/log/nginx/access.log")

print(path.name)
print(path.stem)
print(path.suffix)
print(path.parent)
