### Execute multiple commands sequentially

import sys
import subprocess

commands = [
    ["hostname"],
    ["uptimedf"],
    ["df", "-h"]
]

total_commands = 0
successful_commands = 0
failed_commands = 0


for command in commands:
    try:
        total_commands += 1
        result =  subprocess.run(command, capture_output=True, text=True, check=True)
        command_stdout = result.stdout.strip()
        print(f"Executing: {command}")
        print(command_stdout)
        successful_commands += 1
        print(" ")
    except subprocess.CalledProcessError as e:
        sys.stderr.write(e.stderr)
        sys.stderr.write(f"Return code: {e.returncode}\n")
        failed_commands += 1
        print(" ")

    except FileNotFoundError:
        sys.stderr.write(f"ERROR: {command} is not found\n")
        failed_commands += 1
        print(" ")

print(" ")

print(f"Execution Summary:")
print(f"Total commands: {total_commands}")
print(f"Successful commands: {successful_commands}")
print(f"Failed commands: {failed_commands}")

if failed_commands > 0:
    sys.exit(1)
else:
    sys.exit(0)