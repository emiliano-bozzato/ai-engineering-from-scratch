import json
import urllib.request
import urllib.error

# API key volutamente non valida
TEST_API_KEY = "INVALID_API_KEY_FOR_TESTING"

MODEL = "gemini-3.6-flash"

URL = (
    "https://generativelanguage.googleapis.com/"
    f"v1beta/models/{MODEL}:generateContent"
)

headers = {
    "Content-Type": "application/json",
    "x-goog-api-key": TEST_API_KEY
}

body = {
    "contents": [
        {
            "parts": [
                {
                    "text": "Hello"
                }
            ]
        }
    ]
}

request = urllib.request.Request(
    URL,
    data=json.dumps(body).encode("utf-8"),
    headers=headers,
    method="POST"
)

try:
    with urllib.request.urlopen(
        request,
        timeout=30
    ) as response:

        print("HTTP Status:", response.status)
        print(response.read().decode("utf-8"))

except urllib.error.HTTPError as error:

    print("\n=== ERRORE API ATTESO ===")
    print("HTTP Status:", error.code)

    error_body = error.read().decode("utf-8")
    print("Response:", error_body)

    if error.code in (400, 401, 403):
        print("\nTEST SUPERATO")
        print("Il servizio ha rifiutato la chiave non valida.")

except urllib.error.URLError as error:

    print("\n=== ERRORE DI CONNESSIONE ===")
    print(error.reason)