Task 2B - UDP Client/Server Application

Protocol:
UDP

Port:
7395

Files:
server.py
client.py
readme.txt

Description:
The client sends 200 UDP packets:
Packet-1 to Packet-200

The server:
- Receives packets
- Counts received packets
- Detects missing packets
- Detects out-of-order packets

How to Run:

1. Run server:
python server.py

2. Run client:
python client.py

Expected Result:
The server displays received packets and packet analysis results.

Notes:
UDP is connectionless and unreliable.
UDP does not guarantee delivery or packet order.