
// Define the main asynchronous function for the HTTP client
async function main() {

    // Server URL and endpoint to which the client sends its request
    const serverURL = "http://127.0.0.1:8080/hello";

    console.log("\n==========================================");
    console.log("          HTTP CLIENT STARTED");
    console.log("==========================================");

    try {

        // Display the request details before sending it
        console.log("\n[CLIENT] Preparing HTTP request...");
        console.log("[CLIENT] Request Method : GET");
        console.log(`[CLIENT] Request URL    : ${serverURL}`);

        // Send an HTTP GET request to the Flask server
        console.log("\n[CLIENT] Sending HTTP GET request to server...");

        const response = await fetch(serverURL);

        // Display the HTTP response status received from the server
        console.log("\n========== SERVER RESPONSE ==============");
        console.log(`[CLIENT] HTTP Status Code : ${response.status}`);
        console.log(`[CLIENT] Status Text      : ${response.statusText}`);

        // Convert the JSON response body into a JavaScript object
        const responseData = await response.json();

        // Display the response data received from the server
        console.log("\n[CLIENT] Response Body:");
        console.log(JSON.stringify(responseData, null, 4));

        // Check whether the HTTP request was successful
        if (response.ok) {
            console.log("\n[CLIENT] SUCCESS: Server responded successfully!");
        } else {
            console.log("\n[CLIENT] ERROR: Server returned an unsuccessful status.");
        }

        console.log("==========================================");

    } catch (error) {

        // Handle connection errors or problems while processing the response
        console.log("\n[CLIENT] ERROR: Unable to communicate with the server.");
        console.log(`[CLIENT] Error details: ${error.message}`);
        console.log("[CLIENT] Make sure the Flask server is running.");

    }
}


// Execute the main client function
main();
