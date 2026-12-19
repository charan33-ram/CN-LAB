import socket

HOST = "127.0.0.1"
PORT = 5050

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print("DNS Server is running...")
print("Waiting for client connection...")

client, address = server.accept()
print("Client connected")

domain = client.recv(1024).decode()

try:
    ip = socket.gethostbyname_ex(domain)
    print("DNS Resolution Result:", ip[2])
    response = ", ".join(ip[2])
except socket.gaierror:
    response = "Domain not found"

client.send(response.encode())

client.close()
server.close()
