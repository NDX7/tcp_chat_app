import socket
import sys
flag=0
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
        while flag==0:
               #sender_bloack
                msg=input("enter:")
                s.sendall(("chat:"+msg+"\n").encode("utf-8"))
                flag=1
        while flag!=0:
                conn,addr=listener.accept()
                recived_msg=conn.recv(1024)
                print("client2:",recived_msg)
                conn.close()
                flag=0
        
  
except(KeyboardInterrupt):
    s.close()
    listener.close()
  
