Task 2A - TCP Client/Server Application

Protocol:
TCP

Port:
7394

Files:
server.py
client.py
readme.txt

Description:
The client connects to the server using TCP.
The client sends:
- HELLO SERVER
- Message 1 to Message 10
- DONE

The server:
- Receives all messages in order
- Sends ACK after each message
- Counts total received messages

How to Run:

1. Run server:
python server.py

2. Run client:
python client.py

Expected Result:
The server displays all received messages.
The client receives ACK messages from the server.

Notes:
TCP is reliable and connection-oriented.
TCP guarantees message order and delivery.