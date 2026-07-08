# UDP Client
from socket import *
# Server information
serverName = "localhost"
serverPort = 7395
# Create UDP socket
clientSocket = socket(AF_INET, SOCK_DGRAM)
# Send 200 packets
for i in range(1, 201):
    # Create packet message
    message = "Packet-" + str(i)
    print("Sending:", message)
    # Send packet to server
    clientSocket.sendto(message.encode(), (serverName, serverPort))
# Send DONE message to stop the server
clientSocket.sendto("DONE".encode(), (serverName, serverPort))
print("Finished sending packets")
# Close socket
clientSocket.close()