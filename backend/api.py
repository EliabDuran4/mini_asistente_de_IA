# backend/api.py
from fastapi import FastAPI, Request, Depends, HTTPException
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from assistant_mini_ia.backend.database import SessionLocal
from assistant_mini_ia.backend.models import Conversacion
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
from dotenv import load_dotenv
import openai
import os
import traceback

# ----------------------------
# 🔧 Configuración inicial
# ----------------------------
# Cargar .env desde la raíz del proyecto (no desde backend/)
env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(dotenv_path=env_path)

# Verificar carga de la clave
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    print("❌ No se encontró la clave OPENAI_API_KEY en el archivo .env")
else:
    print(f"✅ Clave de OpenAI cargada correctamente: {api_key[:10]}********")

openai.api_key = api_key

app = FastAPI(title="Asistente Mini IA")

# === Habilitar CORS para frontend ===
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Cambia por ["http://127.0.0.1:5500"] si usas Live Server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ----------------------------
# 📦 Conexión con base de datos
# ----------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ----------------------------
# 🏠 Ruta principal
# ----------------------------
@app.get("/")
def home():
    return {"message": "✅ API del Asistente Mini IA funcionando correctamente"}


# ----------------------------
# 💬 Ruta de chat principal
# ----------------------------
@app.post("/chat")
async def chat(request: Request, db: Session = Depends(get_db)):
    data = await request.json()
    user_message = data.get("message", "")

    if not user_message:
        raise HTTPException(status_code=400, detail="No se recibió mensaje")

    if not openai.api_key:
        raise HTTPException(status_code=500, detail="No se detectó la clave de API de OpenAI")

    try:
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "Eres un asistente útil, claro y conciso."},
                {"role": "user", "content": user_message}
            ]
        )

        reply = response.choices[0].message.content.strip()

        nueva_conversacion = Conversacion(
            mensaje_usuario=user_message,
            respuesta_ia=reply,
            usuario_id=None
        )
        db.add(nueva_conversacion)
        db.commit()

        return {"response": reply}

    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Error en el chat: {e}")


# ----------------------------
# 📩 Ruta usada por frontend
# ----------------------------
@app.post("/mensajes/enviar")
async def enviar_mensaje(request: Request, db: Session = Depends(get_db)):
    data = await request.json()
    user_message = data.get("message", "")

    if not user_message:
        raise HTTPException(status_code=400, detail="No se recibió mensaje")

    try:
        print(f"📩 Mensaje recibido: {user_message}")

        # Verificar API Key
        if not openai.api_key:
            raise Exception("No se encontró la clave de API de OpenAI")

        # Enviar mensaje a OpenAI
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "Eres un asistente útil y educativo."},
                {"role": "user", "content": user_message}
            ]
        )

        reply = response.choices[0].message.content.strip()
        print(f"🤖 Respuesta generada: {reply}")

        nueva_conversacion = Conversacion(
            mensaje_usuario=user_message,
            respuesta_ia=reply,
            usuario_id=None
        )
        db.add(nueva_conversacion)
        db.commit()
        print("✅ Conversación guardada correctamente.")

        return {"usuario": "usuario_demo", "mensaje": user_message, "respuesta": reply}

    except Exception as e:
        print("❌ ERROR DETECTADO:")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Error al enviar mensaje: {e}")


# ----------------------------
# 📜 Historial de conversaciones
# ----------------------------
@app.get("/conversaciones/")
def obtener_conversaciones(db: Session = Depends(get_db)):
    try:
        conversaciones = db.query(Conversacion).order_by(Conversacion.id.desc()).limit(20).all()
        historial = [
            {
                "usuario": c.mensaje_usuario,
                "ia": c.respuesta_ia,
                "fecha": c.fecha.strftime("%Y-%m-%d %H:%M:%S") if c.fecha else None
            }
            for c in conversaciones
        ]
        return {"historial": historial}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener historial: {e}")
