## Validate Python module search paths

import sys

if len(sys.argv) !=2:
    sys.stderr.write("Usage: python3 configure.py <module_path>\n")
    sys.exit(2)

module_path = sys.argv[1]

# Check whether the path already exists in sys.path
if module_path not in sys.path:
    sys.path.append(module_path)
    print(f"Module path added: {module_path}")
else:
    print(f"Module path already available: {module_path}")

## Display all module search paths
print("\nAvailable Python module search paths:")

for path in sys.path:
    print(path)

sys.exit(0)