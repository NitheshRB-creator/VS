import socket

SERVER_IP = "10.101.41.242"   # server IP
PORT = 8020
BUFFER_SIZE = 4096

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((SERVER_IP, PORT))

# Receive filename length
filename_length = int.from_bytes(client.recv(4), "big")

# Receive filename
filename = client.recv(filename_length).decode()
print(f"Receiving file: {filename}")

# Save received file
with open("received_" + filename, "wb") as file:
    while True:
        data = client.recv(BUFFER_SIZE)
        if not data:
            break
        file.write(data)

print("File received successfully.")
client.close()
