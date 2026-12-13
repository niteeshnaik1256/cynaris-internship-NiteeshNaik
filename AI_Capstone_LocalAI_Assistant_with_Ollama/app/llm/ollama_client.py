import requests

from app.config import OLLAMA_MODEL, OLLAMA_BASE_URL, SYSTEM_PROMPT

def generate_response(prompt,system_prompt=None):

    url = f"{OLLAMA_BASE_URL}/api/generate"

    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "system": system_prompt or SYSTEM_PROMPT,
        "stream": False
    }
    response = requests.post(url, json=payload,timeout=120)

    response.raise_for_status()

    result = response.json()

    return result["response"]