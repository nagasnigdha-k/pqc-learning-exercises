
import urllib.request
import ssl

url = "https://127.0.0.1:4443"

# Trust the local self-signed certificate
context = ssl.create_default_context(cafile="cert.pem")

try:
    response = urllib.request.urlopen(
        url,
        context=context
    )

    print("Status:", response.status)
    print("Server Response:")
    print(response.read().decode())

except Exception as e:
    print("Error:", e)
