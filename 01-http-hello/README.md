
# HTTP Client-Server Communication

## Overview

This project demonstrates basic HTTP (Hypertext Transfer Protocol) client-server communication using a client application and an HTTP server.

The client initiates communication by sending an HTTP request to the server. The server receives and processes the request, then returns an HTTP response to the client.

Wireshark is used to capture and inspect the network traffic to understand how HTTP messages are transmitted over the network.

## System Architecture

The communication involves three main components:

1. **HTTP Client:** Initiates an HTTP request.
2. **HTTP Server:** Listens for incoming requests and generates responses.
3. **Wireshark:** Captures and analyzes packets exchanged between the client and server.

## Communication Flow

1. Start the HTTP server.
2. The server listens on the configured IP address and port.
3. Run the client application.
4. The client establishes a connection with the server.
5. The client sends an HTTP request.
6. The server processes the request.
7. The server returns an HTTP response.
8. The client receives and displays the response.
9. Wireshark captures the network traffic for analysis.

## Block Diagram

The following sequence diagram illustrates TCP connection establishment and HTTP request-response communication between the Node.js client and Flask server.

```mermaid
sequenceDiagram
    participant C as Node.js Client
    participant S as Flask Server :8080

    C->>S: TCP SYN
    S->>C: TCP SYN, ACK
    C->>S: TCP ACK

    Note over C,S: TCP Connection Established

    C->>S: HTTP GET /hello
    S->>C: HTTP 200 OK (JSON)

    Note over C,S: HTTP Communication Completed
```

## Repository Structure

```text
01-http-hello/
│
├── client/                 # HTTP client implementation
│
├── server/                 # HTTP server implementation
│
├── images/
│   ├── server-side-execution.png
│   ├── client-side-request.png
│   ├── server-side-response.png
│   ├── client-side-receive-response.png
│   └── wireshack-traffic-capture.png
│
└── README.md
```

## Prerequisites

The following tools are required to execute this project:

- Node.js and npm
- Python 3
- Flask
- Wireshark
- Git

Verify the installations:

```bash
node --version
npm --version
python --version
```

## How to Run the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/nagasnigdha-k/pqc-learning-exercises.git
cd pqc-learning-exercises/01-http-hello
```

### Step 2: Start the HTTP Server

Open a terminal and navigate to the server directory:

```bash
cd server
```

Install the required Python dependencies:

```bash
pip install -r requirements.txt
```

Start the Flask server using the appropriate entry-point file:

```bash
python app.py
```

The Flask server listens on the configured IP address and port `8080`.

**Server-side execution:**

![Server-side execution](images/server-side-execution.png)

### Step 3: Execute the HTTP Client

Open another terminal and navigate to the client directory:

```bash
cd client
```

Install the Node.js dependencies:

```bash
npm install
```

Execute the client application:

```bash
node client.js
```

The Node.js client sends an HTTP GET request to the Flask server:

```text
http://127.0.0.1:8080/hello
```

**Client-side request:**

![Client-side request](images/client-side-request.png)

### Step 4: Observe the Server Response

The Flask server receives the incoming GET request, processes it, and generates an HTTP response containing JSON data.

**Server-side response:**

![Server-side response](images/server-side-response.png)

### Step 5: Receive the HTTP Response at the Client

The client receives the HTTP response from the server and displays the returned data.

**Client-side response reception:**

![Client-side receive response](images/client-side-receive-response.png)

## Wireshark Packet Capture and Analysis

Wireshark is used to capture and analyze the network traffic exchanged between the HTTP client and server.

### Packet Capture Procedure

1. Open Wireshark.
2. Select the appropriate network interface used for client-server communication.
3. Start packet capture.
4. Start the Flask HTTP server.
5. Execute the Node.js client.
6. Allow the HTTP request-response communication to complete.
7. Stop the packet capture.
8. Apply the appropriate display filter to inspect the captured packets.

To filter HTTP traffic:

```text
http
```

To filter TCP traffic on port 8080:

```text
tcp.port == 8080
```

### Wireshark Traffic Capture

The following screenshot shows the packets captured during HTTP client-server communication.

![Wireshark traffic capture](images/wireshack-traffic-capture.png)

### Packet Analysis

The captured packets can be analyzed to understand the different stages of communication.

**1. TCP Three-Way Handshake**

Before exchanging HTTP messages, TCP establishes a connection between the client and server.

The connection establishment involves three steps:

- **SYN:** The client initiates a TCP connection request.
- **SYN-ACK:** The server acknowledges the client's request.
- **ACK:** The client acknowledges the server's response.

This establishes the TCP connection required for communication.

**2. HTTP Request**

After establishing the TCP connection, the client sends an HTTP GET request to the server's `/hello` endpoint.

The request contains information such as:

- HTTP method: GET
- Request URI: `/hello`
- Host: Server address
- HTTP version
- Request headers

**3. HTTP Response**

The Flask server processes the incoming request and returns an HTTP response to the client.

The response contains:

- HTTP status code: `200 OK`
- Content-Type: `application/json` (if configured by the server)
- Response headers
- JSON response body

**4. TCP Connection Termination**

After the request-response exchange, the TCP connection may be closed or kept alive depending on the connection settings.

Wireshark can be used to inspect TCP FIN and ACK packets associated with connection termination, if present.

### Observations

The following observations can be made from the HTTP client-server communication:

- TCP establishes a reliable connection before HTTP data exchange.
- The client initiates communication by sending an HTTP GET request.
- The server processes the request and generates an HTTP response.
- The HTTP response contains a status code and JSON data.
- Wireshark provides visibility into TCP connection establishment and HTTP request-response messages.
- Since HTTP traffic is unencrypted, the request and response contents can be inspected in packet captures.

## Conclusion

This exercise demonstrates the fundamentals of HTTP client-server communication using a Node.js client and a Flask-based HTTP server.

The implementation illustrates how a client establishes a TCP connection, sends an HTTP GET request, and receives an HTTP response from the server.

Wireshark provides visibility into the underlying network communication, allowing us to inspect the TCP three-way handshake, HTTP request and response messages, and TCP connection behavior.

Through this exercise, we gain practical experience with HTTP communication, TCP networking, client-server architecture, and packet-level traffic analysis.
