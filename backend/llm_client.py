# backend/llm_client.py
import os
from dotenv import load_dotenv
import requests
from backend.utils import log_message

load_dotenv()

USE_HUGGINGFACE = os.getenv("USE_HUGGINGFACE", "false").lower() == "true"

# OpenAI config
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

# HuggingFace config
HUGGINGFACE_API_KEY = os.getenv("HUGGINGFACE_API_KEY")
HUGGINGFACE_MODEL = os.getenv("HUGGINGFACE_MODEL", "gpt2")

def query_model(prompt: str) -> str:
    """Consulta el modelo de IA seleccionado."""
    if USE_HUGGINGFACE:
        return query_huggingface(prompt)
    return query_openai(prompt)

def query_openai(prompt: str):
    try:
        import openai
        openai.api_key = OPENAI_API_KEY
        response = openai.ChatCompletion.create(
            model=OPENAI_MODEL,
            messages=[{"role": "user", "content": prompt}]
        )
        text = response.choices[0].message["content"]
        log_message("Respuesta generada con OpenAI.")
        return text
    except Exception as e:
        log_message(f"Error OpenAI: {e}", "ERROR")
        return "Error en OpenAI."

def query_huggingface(prompt: str):
    try:
        headers = {"Authorization": f"Bearer {HUGGINGFACE_API_KEY}"}
        data = {"inputs": prompt}
        response = requests.post(f"https://api-inference.huggingface.co/models/{HUGGINGFACE_MODEL}",
                                 headers=headers, json=data)
        text = response.json()[0]["generated_text"]
        log_message("Respuesta generada con HuggingFace.")
        return text
    except Exception as e:
        log_message(f"Error HuggingFace: {e}", "ERROR")
        return "Error en HuggingFace."
