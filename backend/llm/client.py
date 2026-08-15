"""Ollama HTTP wrapper. The only file that talks to Ollama directly."""

import os

import requests
from dotenv import load_dotenv

load_dotenv()

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:7b")
OLLAMA_EMBED_MODEL = os.getenv("OLLAMA_EMBED_MODEL", "nomic-embed-text")

REQUEST_TIMEOUT = 120


class OllamaError(Exception):
    pass


def chat(system_prompt: str, user_prompt: str, model: str = OLLAMA_MODEL) -> str:
    """Send a chat completion request to Ollama, return the response text."""
    try:
        response = requests.post(
            f"{OLLAMA_BASE_URL}/api/chat",
            json={
                "model": model,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                "stream": False,
            },
            timeout=REQUEST_TIMEOUT,
        )
        response.raise_for_status()
    except requests.RequestException as e:
        raise OllamaError(f"Ollama chat request failed: {e}") from e

    data = response.json()
    try:
        return data["message"]["content"]
    except (KeyError, TypeError) as e:
        raise OllamaError(f"Unexpected Ollama chat response shape: {data}") from e


def embed(text: str, model: str = OLLAMA_EMBED_MODEL) -> list[float]:
    """Request an embedding vector for the given text."""
    try:
        response = requests.post(
            f"{OLLAMA_BASE_URL}/api/embeddings",
            json={"model": model, "prompt": text},
            timeout=REQUEST_TIMEOUT,
        )
        response.raise_for_status()
    except requests.RequestException as e:
        raise OllamaError(f"Ollama embeddings request failed: {e}") from e

    data = response.json()
    try:
        return data["embedding"]
    except (KeyError, TypeError) as e:
        raise OllamaError(f"Unexpected Ollama embeddings response shape: {data}") from e