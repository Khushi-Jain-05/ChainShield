import socket

HOST = "127.0.0.1"
PORT = 9999

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect((HOST, PORT))

device = "device1"
token = "abc123"

data = f"{device},{token}"

client.send(data.encode())

client.close()
