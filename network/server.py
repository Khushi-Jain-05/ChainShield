import socket
import random

HOST = "127.0.0.1"
PORT = 9999

registered_devices = {
    "device1": "abc123"
}

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((HOST, PORT))
server.listen()

print("ChainShield server running...")

while True:

    conn, addr = server.accept()

    data = conn.recv(1024).decode()

    device, token = data.split(",")

    if device in registered_devices and registered_devices[device] == token:

        print("Authenticated:", device)

        packets = random.randint(1, 1000)

        print("Packets observed:", packets)

    else:

        print("Unauthorized device blocked")