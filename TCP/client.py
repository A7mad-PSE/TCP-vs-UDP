from socket import *
import time

serverName = "localhost"
serverPort = 7394

clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName, serverPort))
print("Connected to server")

message = "HELLO SERVER"
print("Sending:", message)
clientSocket.send(message.encode())
ack = clientSocket.recv(1024).decode()
print("From Server:", ack)

for i in range(1, 11):
    message = "Message " + str(i)
    print("Sending:", message)
    clientSocket.send(message.encode())
    ack = clientSocket.recv(1024).decode()
    print("From Server:", ack)
    time.sleep(1)

message = "DONE"
print("Sending:", message)
clientSocket.send(message.encode())
ack = clientSocket.recv(1024).decode()
print("From Server:", ack)

clientSocket.close()
input("Press Enter to close...")  