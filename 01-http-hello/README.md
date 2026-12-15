
# HTTP Client-Server Communication

## Overview

This project demonstrates basic HTTP (Hypertext Transfer Protocol) client-server communication using a client application and an HTTP server.

The client initiates communication by sending an HTTP request to the server. The server receives and processes the request, then returns an HTTP response to the client.

Wireshark is used to capture and inspect HTTP traffic to understand how HTTP request and response messages are exchanged between the client and server.

## System Architecture

The communication involves three main components:

1. **HTTP Client:** Initiates HTTP requests to the server.
2. **HTTP Server:** Receives and processes HTTP requests and generates responses.
3. **Wireshark:** Captures and analyzes HTTP messages exchanged between the client and server.

## Communication Flow

1. Start the HTTP server.
2. The server listens for incoming HTTP requests on the configured IP address and port.
3. Run the client application.
4. The client sends an HTTP request to the server.
5. The server receives the HTTP request.
6. The server processes the requested operation.
7. The server generates and sends an HTTP response.
8. The client receives and displays the HTTP response.
9. Wireshark captures and analyzes the HTTP communication.

## Block Diagram

The following sequence diagram illustrates HTTP request-response communication between the Node.js client and Flask server.

```mermaid
sequenceDiagram
    participant C as Node.js HTTP Client
    participant S as Flask HTTP Server :8080

    C->>S: HTTP GET /hello
    Note over S: Receive and process HTTP request

    S-->>C: HTTP 200 OK (JSON Response)
    Note over C: Receive and display HTTP response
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

## Wireshark HTTP Traffic Capture and Analysis

Wireshark is used to capture and analyze the HTTP traffic exchanged between the client and server.

### Packet Capture Procedure

1. Open Wireshark.
2. Select the appropriate network interface used for client-server communication.
3. Start packet capture.
4. Start the Flask HTTP server.
5. Execute the Node.js client.
6. Allow the HTTP request-response communication to complete.
7. Stop the packet capture.
8. Apply the appropriate display filter to inspect the captured HTTP messages.

To filter HTTP traffic:

```text
http
```

### Wireshark Traffic Capture

The following screenshot shows the HTTP messages captured during client-server communication.

![Wireshark traffic capture](images/wireshack-traffic-capture.png)

### Packet Analysis

The captured HTTP traffic can be analyzed to understand the communication between the HTTP client and server.

**1. HTTP Request**

The Node.js client sends an HTTP GET request to the Flask server's `/hello` endpoint.

The request contains information such as:

- HTTP method: `GET`
- Request URI: `/hello`
- Host: Server address
- HTTP version
- Request headers

**2. HTTP Response**

The Flask server processes the incoming HTTP request and returns an HTTP response to the client.

The response contains:

- HTTP status code: `200 OK`
- Content-Type: `application/json`
- Response headers
- JSON response body

**3. HTTP Request-Response Exchange**

Wireshark allows us to inspect the HTTP request sent by the client and the corresponding HTTP response returned by the server.

The request and response messages can be examined to understand how HTTP enables communication between client and server applications.

### Observations

The following observations can be made from the HTTP client-server communication:

- The client initiates communication by sending an HTTP GET request.
- The server receives and processes the HTTP request.
- The server generates an HTTP response containing a status code and JSON data.
- The client receives and displays the response returned by the server.
- HTTP headers provide additional information about the request and response.
- Wireshark provides visibility into HTTP request and response messages.
- Since HTTP traffic is unencrypted, the request and response contents can be inspected in packet captures.

## Conclusion

This exercise demonstrates the fundamentals of HTTP client-server communication using a Node.js client and a Flask-based HTTP server.

The implementation illustrates how a client sends an HTTP GET request to a server, how the server processes the request, and how an HTTP response containing JSON data is returned to the client.

Wireshark provides visibility into the HTTP communication, allowing us to inspect request methods, request headers, response status codes, response headers, and response body contents.

Through this exercise, we gain practical experience with HTTP communication, client-server architecture, HTTP request-response handling, and packet-level HTTP traffic analysis.
