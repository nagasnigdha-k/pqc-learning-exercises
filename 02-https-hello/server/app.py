
from flask import Flask, jsonify, request

# Create the Flask application
app = Flask(__name__)


# Define an HTTPS GET endpoint at /hello
@app.get("/hello")
def hello():

    # Print information about the incoming HTTPS request
    print("\n========== INCOMING HTTPS REQUEST ==========")
    print(f"Request Method : {request.method}")
    print(f"Request URL    : {request.url}")
    print(f"Client Address : {request.remote_addr}")
    print("============================================")

    # Prepare the JSON response
    response_data = {
        "message": "Hello from Flask!",
        "status": "success",
        "server": "Python Flask HTTPS Server"
    }

    # Display the response message
    print("[SERVER] Preparing HTTPS response...")
    print(f"[SERVER] Response data: {response_data}")
    print("[SERVER] Sending response to client...\n")

    # Return the JSON response with HTTP status code 200
    return jsonify(response_data), 200


# Start the HTTPS server
if __name__ == "__main__":

    print("\n==========================================")
    print("       HTTPS SERVER STARTING")
    print("==========================================")
    print("[SERVER] Application : Flask")
    print("[SERVER] Host        : 127.0.0.1")
    print("[SERVER] Port        : 4443")
    print("[SERVER] Endpoint    : /hello")
    print("[SERVER] Method      : GET")
    print("------------------------------------------")
    print("[SERVER] Waiting for secure connections...")
    print("==========================================\n")

    # Run the Flask server using TLS
    app.run(
        host="127.0.0.1",
        port=4443,
        debug=False,
        ssl_context=("server.crt", "server.key")
    )


