import socket

HOST = "127.0.0.1"
PORT = 5001

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(1)

print("Server running... waiting for connection.")

conn, addr = server_socket.accept()
print(f"Connected by {addr}")

while True:
    data = conn.recv(1024).decode().strip()

    # Handle blank input
    if not data:
        conn.sendall("Error: Input cannot be blank.\n".encode())
        continue

    # Normal processing
    response = f"Received: {data}"
    conn.sendall(response.encode())
