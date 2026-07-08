# UDP Server
from socket import *
# Server port number
serverPort = 7395
# Create UDP socket
serverSocket = socket(AF_INET, SOCK_DGRAM)
# Bind socket to port
serverSocket.bind(('', serverPort))
print("UDP Server is ready")
# List to store received packet numbers
packets = []
while True:
    # Receive packet from client
    message, clientAddress = serverSocket.recvfrom(1024)
    sentence = message.decode()
    # Stop server if DONE received
    if sentence == "DONE":
        break
    print("Received:", sentence)
    # Extract packet number from Packet-1, Packet-2, ...
    number = int(sentence.split("-")[1])
    # Store packet number
    packets.append(number)
# Count missing packets
missing = 0
for i in range(1, 201):
    if i not in packets:
        missing += 1
# Count out-of-order packets
outOfOrder = 0
for i in range(len(packets)-1):
    if packets[i] > packets[i+1]:
        outOfOrder += 1
# Display results
print("\nTotal packets received:", len(packets))
print("Missing packets:", missing)
print("Out-of-order packets:", outOfOrder)
# Close socket
serverSocket.close()