
from flask import Flask, jsonify, request

# Create the Flask application
app = Flask(__name__)


# Define an HTTP GET endpoint at /hello
@app.get("/hello")
def hello():

    # Print information about the incoming HTTP request
    print("\n========== INCOMING HTTP REQUEST ==========")
    print(f"Request Method : {request.method}")
    print(f"Request URL    : {request.url}")
    print(f"Client Address : {request.remote_addr}")
    print("============================================")

    # Prepare the JSON response that will be sent to the client
    response_data = {
        "message": "Hello from Flask!",
        "status": "success",
        "server": "Python Flask Server"
    }

    # Display the response message in the server terminal
    print("[SERVER] Preparing HTTP response...")
    print(f"[SERVER] Response data: {response_data}")
    print("[SERVER] Sending response to client...\n")

    # Return the JSON response with HTTP status code 200 (OK)
    return jsonify(response_data), 200


# Start the Flask development server
if __name__ == "__main__":

    print("\n==========================================")
    print("       HTTP SERVER STARTING")
    print("==========================================")
    print("[SERVER] Application : Flask")
    print("[SERVER] Host        : 127.0.0.1")
    print("[SERVER] Port        : 8080")
    print("[SERVER] Endpoint    : /hello")
    print("[SERVER] Method      : GET")
    print("------------------------------------------")
    print("[SERVER] Waiting for incoming requests...")
    print("==========================================\n")

    # Run the server on localhost, port 8080
    app.run(host="127.0.0.1", port=8080, debug=False)
