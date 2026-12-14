# import requests
# from requests.exceptions import ConnectTimeout

# url = "http://20.106.245.81:80"

# success = 0


# try:
#     for i in range(100):
#         response = requests.get(url, timeout=5)

#         if response.status_code == 200:
#             success += 1
# except ConnectTimeout:
#     print("The connection timed out.")

# print(f"Successful requests: {success}/100")


# server = ("prod-server", "10.0.1.10", 8080)

# # hostname, ip_address, port = server

# hostname = server[0]
# ip_address = server[1]
# port = server[2]

# print(hostname)
# print(ip_address)
# print(port)



# ec2 = {
#     "InstanceId": "i-123",
#     "State": "running",
#     "Region": "us-east-1"
# }

# # print(ec2.keys())
# # print(ec2.values())
# # print(ec2.items())

# for key, value in ec2.items():
#     print(key, ":", value)


# def greet(Course="Python", Name="Ram"):
#     print(f"HI {Name} \nWelcome to {Course} class")

# greet()

# def deploy(application, environment):
#     print(application, environment)

# deploy("prod", "auth")

# class Server:
#     name = "Jenkins"
#     status = "running"

# server1 = Server()
# server2 = Server()

# server1.status = "stopped"

# print(server1.name)
# print(server1.status)

# print(server2.name)
# print(server2.status)


### Below are the objects created from Class in background. 
#server1 = {"name" : "jenkins", "status" : "running"}
#server2 = {"name" : "Jenkins", "status" : "running"}


# class EC2Instance:

#     def __init__(self, name, instance_type, status):
#         self.test = 100
#         self.name = name
#         self.instance_type = instance_type
#         self.status = status

# server1 = EC2Instance("Nginx", "t2.small", "running")
# server2 = EC2Instance("Jenkins", "t3.small", "running")

# print(server1.instance_type)
# print(server2.instance_type)
# print(f"This is server1 var {server1.test}")
# print(server2.test)


## For thes Objects created like this in background
# server1 = {"test" : 100, "name" : "Nginx", "instance_type" : "t2.small", "status" : "running"} 
# server1 = {"test" : 100, "name" : "Jenkins", "instance_type" : "t3.small", "status" : "running"} 




# class Server:

#     @staticmethod
#     def validate_port(port):
#         return 1 <= port <= 65535

#     def val_port(port):
#             # self.port = port
#             return 1 <= port <= 65535

# server1 = Server()

# print(Server.validate_port(800000))

# print(server1.validate_port(8080))

# print("##### Without staticmethod ###########")

# print(Server.val_port(443))

class Server:

    def __init__(self, name):
        self.name = name
        self.__status = "stopped"

    def start(self):
        self.__status = "running"

    def stop(self):
        self.__status = "stopped"

    def get_status(self):
        return self.__status


server1 = Server("Nginx")

server1.start()

print(server1.__status)
print(server1.get_status())
