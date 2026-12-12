import socket
import sys
s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
listener=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
ip,port=sys.argv[1],int(sys.argv[2])
try:
    listener.bind(('0.0.0.0',1111))
    listener.listen()
    s.connect((ip,port))
    

except(OSError):
    print("error")
    sys.exit(1)



try:
    
    while True:
       
        msg=input("enter:")
        s.sendall(("chat:"+msg+"\n").encode("utf-8"))
        conn,addr=listener.accept()
        print("conn",conn)
        print("addr",addr)

except(KeyboardInterrupt):
    s.close()
  
