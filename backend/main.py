from fastapi import FastAPI, UploadFile, File, HTTPException, Form
from pydantic import BaseModel
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pathlib import Path
import os
import logging

# ==================================================
# Environment Configuration
# ==================================================

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"

load_dotenv(dotenv_path=ENV_PATH)

API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# ==================================================
# Logging Configuration
# ==================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# ==================================================
# FastAPI App
# ==================================================

app = FastAPI(
    title="Multimodal Chatbot API",
    description="FastAPI backend using Google Gemini (Text + Image)",
    version="1.0.0"
)

# ==================================================
# Gemini Client
# ==================================================

client = genai.Client(api_key=API_KEY)

# ==================================================
# Request Models
# ==================================================

class ChatRequest(BaseModel):
    message: str

# ==================================================
# Health Check
# ==================================================

@app.get("/")
def health():
    return {"status": "Backend running successfully 🚀"}

# ==================================================
# Text Chat Endpoint
# ==================================================

@app.post("/chat")
def chat(request: ChatRequest):
    try:
        logger.info("Text chat request received")

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=request.message
        )

        return {"answer": response.text}

    except Exception as e:
        logger.error(f"Text chat error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# ==================================================
# Image + Text Chat Endpoint (CORRECT & SAFE)
# ==================================================

@app.post("/chat/image")
async def chat_with_image(
    message: str = Form(...),
    image: UploadFile = File(...)
):
    try:
        logger.info(
            f"Image chat request | filename={image.filename}, type={image.content_type}"
        )

        image_bytes = await image.read()

        image_part = types.Part.from_bytes(
            data=image_bytes,
            mime_type=image.content_type
        )

        response = client.models.generate_content(
            model="gemini-2.5-flash-image",
            contents=[
                message,
                image_part
            ]
        )

        return {"answer": response.text}

    except Exception as e:
        logger.error(f"Image chat error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


