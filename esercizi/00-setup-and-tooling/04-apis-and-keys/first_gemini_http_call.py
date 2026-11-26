import os
import json
import urllib.request
import urllib.error

from dotenv import load_dotenv

# Carica le variabili d'ambiente
load_dotenv()

# Recupera la API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError(
        "GEMINI_API_KEY non trovata nel file .env"
    )

# Configurazione API
MODEL = "gemini-3.6-flash"

URL = (
    "https://generativelanguage.googleapis.com/"
    f"v1beta/models/{MODEL}:generateContent"
)

# Header HTTP
headers = {
    "Content-Type": "application/json",
    "x-goog-api-key": api_key
}

# Corpo della richiesta
body = {
    "contents": [
        {
            "parts": [
                {
                    "text": "What is a neural network in one sentence?"
                }
            ]
        }
    ]
}

# Preparazione della richiesta HTTP
request = urllib.request.Request(
    URL,
    data=json.dumps(body).encode("utf-8"),
    headers=headers,
    method="POST"
)

try:
    # Invio della richiesta
    with urllib.request.urlopen(
        request,
        timeout=30
    ) as response:

        result = json.loads(
            response.read().decode("utf-8")
        )

    # Estrazione della risposta LLM
    print("\n=== RISPOSTA GEMINI HTTP ===")

    text = result["candidates"][0]["content"]["parts"][0]["text"]

    print(text)

    # Informazioni sui token
    usage = result.get("usageMetadata", {})

    print("\n=== TOKEN UTILIZZATI ===")
    print("Input:", usage.get("promptTokenCount"))
    print("Output:", usage.get("candidatesTokenCount"))

except urllib.error.HTTPError as error:

    print("\n=== ERRORE HTTP ===")
    print("Status:", error.code)
    print("Response:", error.read().decode("utf-8"))

except urllib.error.URLError as error:

    print("\n=== ERRORE DI CONNESSIONE ===")
    print(error.reason)