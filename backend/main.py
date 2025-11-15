# backend/main.py
import sys, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import uvicorn
from assistant_mini_ia.backend.api import app

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
