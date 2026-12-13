import requests

from app.config import OLLAMA_MODEL, OLLAMA_BASE_URL

def generate_response(prompt):

    url = f"{OLLAMA_BASE_URL}/api/generate"

    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(url, json=payload)

    response.raise_for_status()

    result = response.json()

    return result["response"]