

# HTTPS Hello — Ubuntu (WSL2) Setup and Execution Guide

This guide demonstrates HTTPS communication between a Python Flask server and a Node.js client using TLS 1.3. It covers Ubuntu setup, certificate generation, dependency installation, connection verification, packet capture, and Wireshark analysis.

## 1. Install Ubuntu on Windows

Open PowerShell as Administrator:

```powershell
wsl --install
```

Restart Windows if prompted. Launch Ubuntu and create your Linux username and password.

Verify WSL2:

```powershell
wsl --list --verbose
```

## 2. Install Required Packages

In Ubuntu:

```bash
sudo apt update
sudo apt upgrade -y

sudo apt install -y python3 python3-pip python3-venv
sudo apt install -y nodejs npm
sudo apt install -y openssl tcpdump git curl
```

Verify installations:

```bash
python3 --version
pip3 --version
node --version
npm --version
openssl version
tcpdump --version
```

## 3. Get the Project

Clone the repository:

```bash
git clone https://github.com/nagasnigdha-k/pqc-learning-exercises.git
cd pqc-learning-exercises/02-https-hello
```

Or navigate to the existing project on the Windows D: drive:

```bash
cd /mnt/d/Codespace/pqc-learning-exercises/02-https-hello
```

Create the capture directory if needed:

```bash
mkdir -p images captures
```

## 4. Generate SSL/TLS Certificates

Navigate to the server directory:

```bash
cd server
```

Generate a 2048-bit RSA private key:

```bash
openssl genrsa -out server.key 2048
```

Generate a self-signed certificate:

```bash
openssl req -x509 -new -key server.key \
-out server.crt -days 365 \
-subj "/CN=localhost" \
-addext "subjectAltName=IP:127.0.0.1,DNS:localhost"
```

Inspect the certificate:

```bash
openssl x509 -in server.crt -text -noout
```

Check its subject and validity:

```bash
openssl x509 -in server.crt -noout -subject -dates
```

Copy the certificate to the client:

```bash
cp server.crt ../client/server.crt
```

Return to the project directory:

```bash
cd ..
```

## 5. Set Up and Run the Python HTTPS Server

```bash
cd server

python3 -m venv .venv
source .venv/bin/activate

pip install --upgrade pip
pip install -r requirements.txt
```

Start the server:

```bash
python app.py
```

The Flask HTTPS server should be available at:

```text
https://127.0.0.1:4443
```

Keep this terminal running.

### Server execution

![Server execution in Ubuntu](images/server-execution.png)

## 6. Set Up and Run the Node.js Client

Open a second Ubuntu terminal.

```bash
cd /mnt/d/Codespace/pqc-learning-exercises/02-https-hello/client
```

If the repository was cloned inside Ubuntu, use its corresponding path instead.

Initialize the project if needed:

```bash
npm init -y
```

Install Undici:

```bash
npm install undici
```

Verify the dependency:

```bash
npm list undici
```

The client should import both functions from the same package:

```javascript
const { Agent, fetch } = require("undici");
```

Run the client:

```bash
node client.js
```

The client should successfully connect to the HTTPS server and receive its response.

### Client execution

![Client execution in Ubuntu](images/client-execution.png)

## 7. Verify the HTTPS Connection

Open another Ubuntu terminal:

```bash
cd /mnt/d/Codespace/pqc-learning-exercises/02-https-hello
```

Use OpenSSL to inspect and verify the TLS connection:

```bash
openssl s_client \
-connect 127.0.0.1:4443 \
-CAfile client/server.crt \
-verify_ip 127.0.0.1
```

Look for:

```text
Verify return code: 0 (ok)
```

This indicates successful verification using the supplied trusted certificate.

Press `Ctrl+C` to exit.

You can also test the endpoint using curl:

```bash
curl --cacert client/server.crt https://127.0.0.1:4443/hello
```

## 8. Capture HTTPS Traffic Using tcpdump

Open another Ubuntu terminal and navigate to the project directory:

```bash
cd /mnt/d/Codespace/pqc-learning-exercises/02-https-hello
```

Start packet capture:

```bash
sudo tcpdump -i lo -nn -s 0 \
-w captures/https-hello.pcap \
'tcp port 4443'
```

While tcpdump is running, switch to the client terminal and execute:

```bash
node client.js
```

Return to the tcpdump terminal and press `Ctrl+C` to stop the capture.

The packet capture will be saved as:

```text
captures/https-hello.pcap
```

### tcpdump execution

![tcpdump execution in Ubuntu](images/tcpdump-execution.png)

## 9. Open and Analyze the Capture in Wireshark

Launch Wireshark on Windows.

Open the captured file:

```text
D:\Codespace\pqc-learning-exercises\02-https-hello\captures\https-hello.pcap
```

Select **File → Open**, navigate to the capture file, and open it.

### Wireshark capture

![HTTPS capture opened in Wireshark](images/wireshark-capture.png)

### Useful Wireshark display filters

| Filter | Purpose |
|---|---|
| `tls` | Display TLS packets |
| `tcp.port == 4443` | Display traffic involving port 4443 |
| `tcp.flags.syn == 1` | Identify TCP connection initiation |
| `tls.handshake.type == 1` | Identify Client Hello |
| `tls.handshake.type == 2` | Identify Server Hello |
| `tls.record.content_type == 23` | Identify TLS application-data records |

### Understanding the captured packets

The capture demonstrates the following stages:

1. TCP three-way handshake: SYN, SYN-ACK, and ACK.
2. Client Hello: The client begins TLS negotiation.
3. Server Hello: The server responds and negotiates TLS parameters.
4. Encrypted TLS handshake: Most TLS 1.3 handshake messages after Server Hello are encrypted.
5. Encrypted application data: HTTPS request and response.
6. Connection termination: FIN and ACK packets close the TCP connection.

The observed capture contained 19 packets. The exact count may vary between executions.

## 10. HTTP vs HTTPS

| Feature | HTTP | HTTPS |
|---|---|---|
| Encryption | No | Yes |
| Confidentiality | Not provided | Provided by TLS |
| Server authentication | Not provided by HTTP | Certificate-based |
| Default port | 80 | 443 |
| Application data visibility | Generally readable | Encrypted |

## 11. Experiment Observations

- Generated a self-signed RSA-2048 certificate using OpenSSL.
- Configured a Flask server to use HTTPS on port 4443.
- Installed Node.js dependencies and used Undici for the HTTPS client.
- Configured the client to trust the server certificate.
- Verified the TLS connection using OpenSSL.
- Captured network traffic using tcpdump.
- Inspected TCP and TLS records using Wireshark.

## 12. Conclusion

This experiment demonstrates HTTPS communication using TLS 1.3 between a Python Flask server and a Node.js client.

A self-signed RSA certificate was generated using OpenSSL. The client used the certificate to verify the server and establish a secure connection.

The network traffic was captured using tcpdump and analyzed in Wireshark, demonstrating TCP connection establishment, TLS negotiation, encrypted application data, and connection termination.

