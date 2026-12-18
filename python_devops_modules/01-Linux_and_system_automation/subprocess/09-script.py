### Kubernetes automation using subprocess

import sys
import subprocess

total_pods = 0
running_pods = 0
non_running_pods = 0

unhealthy_pods = {}

sample_output = """auth-pod-1    1/1    Running            0    10m
auth-pod-2    1/1    Running            0    10m
auth-pod-3    0/1    CrashLoopBackOff   5    10m
auth-pod-4    0/1    Pending            0    2m
auth-pod-5    0/1    ImagePullBackOff   0    5m"""

try:
    result = subprocess.run(["echo", sample_output], capture_output=True, text=True, check=True, timeout=30)
    for line in result.stdout.splitlines():

        if not line.strip():
            continue


        columns = line.split()
        
        pod_name = columns[0]
        pod_status = columns[2]

        total_pods += 1

        if pod_status == "Running":
            running_pods += 1
        else:
            non_running_pods += 1
            unhealthy_pods[pod_name] = pod_status

except subprocess.CalledProcessError as e:
    sys.stderr.write(e.stderr)
    sys.stderr.write(f"Return code: {e.returncode}\n")
    sys.exit(1)

except subprocess.TimeoutExpired:
    sys.stderr.write("ERROR: Command execution timed out.\n")
    sys.exit(3)

except FileNotFoundError:
    sys.stderr.write("ERROR: Command not found.\n")
    sys.exit(1)


# Display unhealthy pods
if unhealthy_pods:
    print("Unhealthy pods:")

    for pod_name, pod_status in unhealthy_pods.items():
        print(f"{pod_name} : {pod_status}")

# Display summary
print("\nPod Health Summary:")
print(f"Total pods: {total_pods}")
print(f"Running pods: {running_pods}")
print(f"Non-running pods: {non_running_pods}")

# Validate final status
if total_pods == 0:
    sys.stderr.write("ERROR: No pods found.\n")
    sys.exit(1)

elif non_running_pods > 0:
    sys.stderr.write("ERROR: Some pods are not running.\n")
    sys.exit(1)

else:
    print("All pods are running successfully.")
    sys.exit(0)