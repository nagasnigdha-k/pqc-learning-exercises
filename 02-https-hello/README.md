# 02 - HTTPS Client-Server Communication

## Objective
Secure a simple HTTP client and server with TLS, then inspect the traffic in Wireshark.

## What changes from HTTP
| Item | HTTP | HTTPS (this exercise) |
|---|---|---|
| URL | `http://` | `https://localhost:4443` |
| Server | No certificate | `cert.pem` and `key.pem` |
| Client | No trust setup | Must trust `cert.pem` |
| Data on the wire | Readable | Encrypted |

## Flow
```mermaid
sequenceDiagram
    participant C as Python Client
    participant S as Python Server :4443
    Note over C,S: TCP handshake
    C->>S: Client Hello (supported versions, ciphers, key share)
    S->>C: Server Hello (chosen cipher, key share)
    S->>C: Certificate and proof of private key
    Note over C: Verify certificate
    C->>S: Finished
    C->>S: GET / (encrypted)
    S->>C: 200 OK text (encrypted)
```

## Files
```text
02-https-hello/
├── server/
│   ├──app.py               Python HTTPS server
│   ├──mini.cnf             Minimal OpenSSL config
├── client/     
│   ├──client.py            Python HTTPS client
├── images/                 Screenshots
│   ├──client-side-service
│   ├──server-ready
│   ├──server-side-response
│   ├──wireshark-traffic-capture
└── README.md
```

## Prerequisites
Python 3, OpenSSL 1.1.1 or later, Wireshark with Npcap. No extra Python packages are needed. Commands are for Windows Command Prompt.

## Step 1: Create the certificate and private key
From `02-https-hello/server`:
```bat
(echo [req]& echo distinguished_name=dn& echo [dn]) > mini.cnf
openssl req -x509 -newkey rsa:2048 -nodes -keyout key.pem -out cert.pem -days 30 -subj "/CN=localhost" -addext "subjectAltName=DNS:localhost,IP:127.0.0.1" -config mini.cnf
copy cert.pem ..\client\
```

- `key.pem`: private key. Keep it secret and **never upload it**.
- `cert.pem`: public certificate. The client uses it to verify the server.

## Step 2: Start the server
In the `server` folder:
```bat
python app.py
```
Keep this terminal open.

![Server ready](images/server-ready.png)

## Step 3: Run the client
In a second terminal, from `02-https-hello/client`:
```bat
python client.py
```

Server ready:

![Server ready](images/server-ready.png)

Server response log:

![Server-side response](images/server-side-response.png)

Successful result (`Status: 200`):

![Client request success](images/client-request-service.png)

## Step 4: Capture in Wireshark
1. Capture on **Adapter for loopback traffic capture**.
2. Use the display filter `tcp.port == 4443`.
3. If TLS is not labelled, right-click a packet, choose **Decode As**, and select **TLS**.
4. Run the client again.
5. Open **Client Hello** and check `supported_versions` and `supported_groups`.

![Wireshark traffic capture](images/wireshark-traffic-capture.png)