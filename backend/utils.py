# backend/utils.py
import os
import json
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_PATH = BASE_DIR / "config.json"
LOGS_DIR = BASE_DIR / "logs"
LOGS_DIR.mkdir(exist_ok=True)

def load_config():
    """Carga la configuración del archivo config.json."""
    if CONFIG_PATH.exists():
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"db_url": "sqlite:///db/assistant_tasks.db"}

def save_config(data: dict):
    """Guarda configuración en config.json."""
    with open(CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

def log_message(message: str, level: str = "INFO"):
    """Escribe mensajes en logs/backend.log."""
    log_file = LOGS_DIR / "backend.log"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] [{level}] {message}\n")

    print(f"[{level}] {message}")
