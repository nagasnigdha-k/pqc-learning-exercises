
from http.server import HTTPServer, BaseHTTPRequestHandler
import ssl

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        message = b"Hello Client! HTTPS Server is working."

        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(message)))
        self.end_headers()

        self.wfile.write(message)

        print("Client request received:", self.path)

server = HTTPServer(("127.0.0.1", 4443), MyHandler)

context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain("cert.pem", "key.pem")

server.socket = context.wrap_socket(
    server.socket,
    server_side=True
)

print("HTTPS Server running at https://localhost:4443")

server.serve_forever()
