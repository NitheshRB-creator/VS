import socket

s = socket.socket()

s.bind(("0.0.0.0", 5000))  # Listen on all network interfaces
s.listen(1)

print("Server waiting...")

conn, addr = s.accept()
print("Connected by:", addr)

msg = conn.recv(1024).decode()
print("Received:", msg)

conn.close()
s.close()