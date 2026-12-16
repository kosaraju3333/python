## Read logs using sys.stdin

import sys
total_lines = 0
error_lines = 0

### below is one way of reading data ####
#### python3 04-script.py < app.log #######
for line in sys.stdin:
    l = line.strip()
    if l.startswith("ERROR"):
        print(l)
        error_lines += 1
    total_lines += 1 


######### Another way of reading #############
#### cat application.log | python3 04-script.py #######
# data = sys.stdin.read()

# for line in data.splitlines():
#     l = line.strip()
#     if l.startswith("ERROR"):
#         print(l)
#         error_lines += 1
#     total_lines += 1 

print(f"Total log lines: {total_lines}")
print(f"Total error lines: {error_lines}")

if error_lines > 0:
    sys.exit(1)
else:
    sys.exit(0)