
import socket

HOST = "127.0.0.1"
PORT = 5050

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

domain = input("Enter domain name: ")

client.send(domain.encode())

response = client.recv(1024).decode()

print("DNS Resolution Result:")
print("IP Address(es):", response)

client.close()