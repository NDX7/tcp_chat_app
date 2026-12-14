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
    conn,addr=listener.accept()
    while True:
        while flag==0:
               #sender_bloack
                msg=input("enter:")
                s.sendall(("chat:"+msg+"\n").encode("utf-8"))
                flag=1
        while flag!=0:
                
                recived_msg=conn.recv(1024)
                print("client2:",recived_msg)
                
                flag=0
        
  
except(KeyboardInterrupt):
    s.close()
    conn.close()
    listener.close()
  
