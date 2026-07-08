from socket import *

serverPort = 7394
serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.bind(('', serverPort))
serverSocket.listen(1)
print("The server is ready to receive")

connectionSocket, addr = serverSocket.accept()
print("Connection from:", addr)

count = 1
while True:
    sentence = connectionSocket.recv(1024).decode()
    print("Received from client:", sentence)
    
    ack = "ACK " + str(count)
    connectionSocket.send(ack.encode())
    count += 1
    
    if sentence == "DONE":
        break  

connectionSocket.close()   
serverSocket.close()       
input("Press Enter to close...")