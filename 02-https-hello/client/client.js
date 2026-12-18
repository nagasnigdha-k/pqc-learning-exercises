
const fs = require("fs");
const { Agent, fetch } = require("undici");

// Define the main asynchronous function for the HTTPS client
async function main() {

    // Server URL and endpoint
    const serverURL = "https://127.0.0.1:4443/hello";

    console.log("\n==========================================");
    console.log("          HTTPS CLIENT STARTED");
    console.log("==========================================");

    let dispatcher;

    try {

        // Display request details
        console.log("\n[CLIENT] Preparing HTTPS request...");
        console.log("[CLIENT] Request Method : GET");
        console.log(`[CLIENT] Request URL    : ${serverURL}`);

        // Load the server certificate
        const certificate = fs.readFileSync("server.crt");

        // Configure TLS certificate verification
        dispatcher = new Agent({
            connect: {
                ca: certificate
            }
        });

        // Send HTTPS GET request
        console.log("\n[CLIENT] Establishing TLS connection...");

        const response = await fetch(serverURL, {
            dispatcher: dispatcher
        });

        // Display response status
        console.log("\n========== SERVER RESPONSE ==============");
        console.log(`[CLIENT] HTTP Status Code : ${response.status}`);
        console.log(`[CLIENT] Status Text      : ${response.statusText}`);

        // Convert JSON response
        const responseData = await response.json();

        // Display response
        console.log("\n[CLIENT] Response Body:");
        console.log(JSON.stringify(responseData, null, 4));

        if (response.ok) {
            console.log("\n[CLIENT] SUCCESS: Server responded successfully!");
        } else {
            console.log("\n[CLIENT] ERROR: Server returned an unsuccessful status.");
        }

        console.log("==========================================");

    } catch (error) {

        console.log("\n[CLIENT] ERROR: Unable to communicate with the server.");
        console.log(`[CLIENT] Error details: ${error.message}`);
        console.log("[CLIENT] Full error:", error);
        console.log("[CLIENT] Cause:", error.cause);
        console.log("[CLIENT] Make sure the Flask server is running.");

    } finally {

        if (dispatcher) {
            await dispatcher.close();
        }
    }
}

// Execute the main client function
main();
