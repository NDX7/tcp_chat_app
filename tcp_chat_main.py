import socket
server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.connect(("192.168.1.9", 1111))
try:
    while True:
        server.sendall(b"test_server_hello\n")
except KeyboardInterrupt:
    server.close()