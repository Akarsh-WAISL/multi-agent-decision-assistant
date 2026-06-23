import requests
import time
import json
import re


def clean_json_response(text):
    text = text.strip()

    text = text.replace("```json", "")
    text = text.replace("```", "")
    text = text.strip()

    try:
        return json.loads(text)
    except:
        return {
            "raw_response": text
        }
OLLAMA_URL = "http://localhost:11434/api/generate"

def call_ollama(model: str, prompt: str) -> dict:

    start_time = time.time()

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0
            }
        },
        timeout=120
    )

    response.raise_for_status()

    latency = round(
        time.time() - start_time,
        2
    )

    result = response.json()

    prompt_tokens = result.get(
        "prompt_eval_count",
        0
    )

    response_tokens = result.get(
        "eval_count",
        0
    )

    total_tokens = (
        prompt_tokens +
        response_tokens
    )

    return {
        "model": model,

        "latency": latency,

        "response": result["response"],

        "prompt_tokens": prompt_tokens,

        "response_tokens": response_tokens,

        "total_tokens": total_tokens
    }

def health_check():
    try:
        response = requests.get(
            "http://localhost:11434/api/tags",
            timeout=5
        )
        return response.status_code == 200

    except Exception:
        return False