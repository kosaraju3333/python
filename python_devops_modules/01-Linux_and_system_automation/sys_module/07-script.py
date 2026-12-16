## Filter logs based on command-line arguments

import sys

total_log_lines = 0
matching_log_lines = 0

if len(sys.argv) != 2:
    sys.stderr.write("Usage: python3 configure.py <search string>\n")
    sys.exit(2)

filter_string = sys.argv[1]

if filter_string not in ["INFO", "WARNING", "ERROR"]:
    sys.stderr.write("Invalid search string: Allowed INFO , WARNING, ERROR only\n")
    sys.exit(2)

for line in sys.stdin:
    l = line.strip()

    if l.startswith(filter_string):
        print(l)
        matching_log_lines += 1

    ################## Another Way ###################
    # if filter_string in ["INFO", "WARNING", "ERROR"]:
    #     if l.startswith(filter_string):
    #         print(l)
    #         matching_log_lines += 1

    total_log_lines += 1 

print(f"Total log lines: {total_log_lines}")
print(f"Matching log lines: {matching_log_lines}")

# Validate matching count
if matching_log_lines == 0:
    sys.stderr.write("No matching lines found\n")
    sys.exit(1)

sys.exit(0)