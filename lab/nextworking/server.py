import socket

HOST = "127.0.0.1"
PORT = 9001

server = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

server.setsockopt(
    socket.SOL_SOCKET,
    socket.SO_REUSEADDR,
    1
)

server.bind((HOST,PORT))

server.listen(5)

print(f"server running on{HOST}:{PORT}")

try:
    connection , address = server.accept()

    with connection:
            print(f"Client connected{address}")

            data = connection.recv(4096)

            if not data:
                pass

            print(f"Recevied :{data.decode()}")
            connection.sendall(
                b"Hello from NexusGate Server"
            )

finally:
    server.close()