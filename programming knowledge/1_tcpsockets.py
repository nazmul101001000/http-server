import socket
import sys

try:
  sock = socket.socket(family = socket.AF_INET, type = socket.SOCK_STREAM)

except socket.error as err:
  print("Failed to create a socket")
  print("Reason" + err)
  sys.exit()

print("Socket created")

target_host = input("Enter the target host to connect: ")
target_port = input("Enter the target port: ")

try: 
  sock.connect((target_host, int(target_port)))
  print("socket connected to " + target_host + " on port " + target_port)
  sock.shutdown(2)
except socket.error as err: 
  print("Failed to connect" + target_host + target_port)
  print("reason" + str(err))
