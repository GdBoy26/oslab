import socket
import os
import signal
import sys
import time

PORT = 8080

def handle_sigint(signum, frame):
    print("\n[Signal] Interrupt caught! Closing sockets...")
    sys.exit(0)

signal.signal(signal.SIGINT, handle_sigint)

pid = os.fork()

if pid == 0:
    time.sleep(1)  
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(("127.0.0.1", PORT))
    client.send(b"Hello from Client!")
    data = client.recv(1024).decode()
    print("[Client] Received:", data)
    client.close()

else:
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("127.0.0.1", PORT))
    server.listen(1)
    print("[Server] Listening on port", PORT)

    conn, addr = server.accept()
    print("[Server] Connected to", addr)

    data = conn.recv(1024).decode()
    print("[Server] Received:", data)

    conn.send(b"Hello from Server!")
    conn.close()
    server.close()
