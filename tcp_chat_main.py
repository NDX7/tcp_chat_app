import socket
import sys
s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
ip=sys.argv[1]
port=int(sys.argv[2])
try:
    s.connect((ip,port))
    s.sendall(b"test_server_hello\n")
  
except (KeyboardInterrupt,OSError):
    print("error...(port/ip issue / keyboardinterupt)")
    s.close()