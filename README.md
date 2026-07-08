<!-- Header Banner -->
<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/TCP-7394-brightgreen?logo=git&logoColor=white" alt="TCP Port"/>
  <img src="https://img.shields.io/badge/UDP-7395-orange?logo=git&logoColor=white" alt="UDP Port"/>
  <img src="https://img.shields.io/badge/License-MIT-lightgrey" alt="License"/>
  <img src="https://img.shields.io/badge/Status-Completed-success" alt="Status"/>
</p>

# 🌐 TCP vs UDP – A Client/Server Showdown

> **Two Python apps. Two protocols. One clear comparison.**  
> See exactly why TCP is reliable but heavy, and UDP is fast but reckless.

---

## 📖 Table of Contents
- [🎯 The Mission](#-the-mission)
- [⚙️ How They Work (Visualized)](#️-how-they-work-visualized)
- [📁 Project Structure](#-project-structure)
- [⚖️ Head-to-Head Comparison](#️-head-to-head-comparison)
- [💻 How to Run](#-how-to-run)
- [📊 Expected Results](#-expected-results)
- [🧠 Key Takeaways](#-key-takeaways)

---

## 🎯 The Mission

We built two separate client-server applications to **visually and practically demonstrate** the core differences between:

| Protocol | Characteristic |
|----------|----------------|
| **TCP**  | Connection-oriented, Guaranteed delivery, In-order packets. |
| **UDP**  | Connectionless, Best-effort delivery, No ordering guarantee. |

---

## ⚙️ How They Work (Visualized)

Here is a **sequence diagram** that GitHub renders automatically. Look at the difference in the handshake and acknowledgment:

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    
    rect rgb(200, 230, 255)
    Note over C,S: 🔵 TCP (Reliable & Ordered)
    C->>S: SYN (Connect)
    S->>C: SYN-ACK
    C->>S: ACK (Connected)
    loop Send Messages
        C->>S: Message + Data
        S->>C: ACK (Confirmation)
    end
    C->>S: DONE
    S->>C: Final ACK
    end

    rect rgb(255, 220, 200)
    Note over C,S: 🔴 UDP (Fire & Forget)
    loop Send 200 Packets
        C->>S: Packet-1 (No ACK)
        C->>S: Packet-2 (No ACK)
        Note over C,S: ⚠️ Packets may drop or reorder!
    end
    C->>S: DONE (Stop Server)
    end
```

---

## 📁 Project Structure

```bash
Pro1/Task2/
├── 📂 TCP/                    # Task 2A
│   ├── 🐍 server.py           # Listens on port 7394, sends ACKs
│   ├── 🐍 client.py           # Sends HELLO, Messages 1-10, DONE
│   └── 📄 readme.txt          # Internal notes
├── 📂 UDP/                    # Task 2B
│   ├── 🐍 server.py           # Listens on port 7395, counts stats
│   ├── 🐍 client.py           # Sends Packet-1 to Packet-200
│   └── 📄 readme.txt          # Internal notes
├── 🚫 .gitignore              # Ignores Python cache
└── 📄 README.md               # You are here!
```

---

## ⚖️ Head-to-Head Comparison

| Feature | 🔵 TCP (Port 7394) | 🔴 UDP (Port 7395) |
|---------|---------------------|---------------------|
| **Connection** | ✅ 3-Way Handshake | ❌ Fire & Forget |
| **Reliability** | ✅ Guaranteed delivery | ⚠️ Best effort (packets drop) |
| **Packet Order** | ✅ Perfect order | ⚠️ May arrive out-of-order |
| **Server Logic** | Replies with `ACK n` | Counts missing & out-of-order |
| **Data Sent** | `Message 1` → `Message 10` | `Packet-1` → `Packet-200` |

---

## 💻 How to Run

### Prerequisites
- 🐍 Python 3.x installed.
- No external libraries needed (pure `socket` module).

### 1️⃣ Run the TCP Server & Client
Open **two terminals**.

**Terminal 1 (Server)**
```bash
cd TCP
python server.py
```
**Terminal 2 (Client)**
```bash
cd TCP
python client.py
```

### 2️⃣ Run the UDP Server & Client
Again, open **two terminals**.

**Terminal 1 (Server)**
```bash
cd UDP
python server.py
```
**Terminal 2 (Client)**
```bash
cd UDP
python client.py
```

---

## 📊 Expected Results

### 🖥️ TCP Terminal Output (Server side)
```bash
$ python server.py
The server is ready to receive
Connection from: ('127.0.0.1', 54322)
Received from client: HELLO SERVER
Received from client: Message 1
Received from client: Message 2
... (all the way to 10)
Received from client: DONE
```
✅ **Nothing is missing. Everything is in order.** 

### 🖥️ UDP Terminal Output (Server side)
```bash
$ python server.py
UDP Server is ready
Received: Packet-1
Received: Packet-3
Received: Packet-2   # <-- 🚨 Out of order!
Received: Packet-5
... (skips Packet-4 entirely) # <-- 🚨 Missing!
Received: DONE

Total packets received: 198
Missing packets: 2
Out-of-order packets: 5
```
⚠️ **Packets are lost, and they arrive scrambled!**

---

## 🧠 Key Takeaways

- 📦 **TCP** is like a registered mail service: you get a receipt for every package, and they arrive in the exact order they were sent. (Slow but safe).
- 📮 **UDP** is like throwing paper airplanes out of a window: fast and cheap, but many will get lost or land on the wrong desk. (Fast but risky).
- 🛠️ **When to use what?** 
  - Use **TCP** for web browsing, emails, file transfers (accuracy matters).
  - Use **UDP** for live streaming, VoIP, and gaming (speed matters more than a lost packet here and there).

---

## 📄 License
This project is open-source and available under the [MIT License](https://opensource.org/licenses/MIT).

---

⭐ **If this helped you understand the difference, consider starring the repo!** ⭐
