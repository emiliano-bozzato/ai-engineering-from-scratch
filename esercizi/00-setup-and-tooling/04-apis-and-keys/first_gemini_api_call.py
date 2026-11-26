import os
from dotenv import load_dotenv
from google import genai

# Carica le variabili dal file .env
load_dotenv()

# Recupera la chiave API
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError(
        "GEMINI_API_KEY non trovata nel file .env"
    )

# Inizializza il client Gemini
client = genai.Client(api_key=api_key)

# Modello alternativo disponibile nel Free Tier
MODEL = "gemini-3.6-flash"

# Prima richiesta LLM
response = client.models.generate_content(
    model=MODEL,
    contents="What is a neural network in one sentence?"
)

# Visualizza la risposta
print("\n=== RISPOSTA GEMINI ===")
print(response.text)

# Informazioni sull'utilizzo dei token
if response.usage_metadata:
    print("\n=== TOKEN UTILIZZATI ===")
    print(
        "Input:",
        response.usage_metadata.prompt_token_count
    )
    print(
        "Output:",
        response.usage_metadata.candidates_token_count
    )