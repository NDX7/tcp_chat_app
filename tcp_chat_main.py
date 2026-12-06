import socket

server=socket.create_connection(("192.168.1.3", 8080))
server.sendall(b"hello\n")
server.close()