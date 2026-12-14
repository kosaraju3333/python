#!/usr/bin/python3

import re

ip_pattern = r'\d{1,3}[.]\d{1,3}[.]\d{1,3}[.]\d{1,3}' 
error_ip_count = { }
count_500 = 0
count_502 = 0

with open("/Users/ramakrishnakosaraju/spontansolutions/python/scripts/access.log", "r") as file:
    line = file.readlines()
    for l in line:
        if "500" in l:
            ip = re.findall(ip_pattern, l)
            ip_dist = ip[0]
            count_500 = count_500 +1
            error_ip_count[ip_dist] = count_500
        elif "502" in l:
            ip = re.findall(ip_pattern, l)
            ip_dist = ip[0]
            count_502 = count_502 + 1
            error_ip_count[ip_dist] = count_502

for ip, count in error_ip_count.items():
    print(f"{ip}: {count} errors")
