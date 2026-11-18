import socket

HOST = '127.0.0.1'   # localhost
PORT = 5001          # port number
BUFFER_SIZE = 1024

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, PORT))
    server_socket.listen(1)
    print(f"Server listening on {HOST}:{PORT}")

    conn, addr = server_socket.accept()
    print(f"Connected by {addr}")

    # Receive filename from client
    filename = conn.recv(BUFFER_SIZE).decode()
    print(f"Client requested file: {filename}")

    try:
        with open(filename, "rb") as f:
            while True:
                bytes_read = f.read(BUFFER_SIZE)
                if not bytes_read:
                    break
                conn.sendall(bytes_read)
        print("File sent successfully.")
    except FileNotFoundError:
        print("File not found.")
        conn.sendall(b"ERROR: File not found")

    conn.close()
    server_socket.close()

if __name__ == "__main__":
    start_server()
