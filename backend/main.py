# backend/main.py
from fastapi import FastAPI
from pydantic import BaseModel
from backend.core.ChatEngine import ChatEngine
from backend.tools.FiltruLimbaj import get_bad_words_list
from backend.tools.image_generator import get_book_cover_path
from backend.tools.TextToSpeech import speak_text
import re

app = FastAPI()
engine = ChatEngine()

class PromptRequest(BaseModel):
    prompt: str

class TitleRequest(BaseModel):
    title: str

class SpeechRequest(BaseModel):
    text: str

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/recommend")
def recommend(data: PromptRequest):
    prompt = data.prompt.lower()

    if any(word in prompt for word in get_bad_words_list()):
        return {"error": "⚠️ Te rugăm să reformulezi fără cuvinte ofensatoare."}

    response, summary = engine.get_recommendation(prompt)
    match = re.search(r"Îți recomand cartea \*\*(.+?)\*\*", response)
    title = match.group(1) if match else "carte necunoscută"
    image_url = get_book_cover_path(title)

    return {
        "response": response,
        "summary": summary,
        "title": title,
        "image_url": image_url
    }

@app.post("/cover")
def get_cover(data: TitleRequest):
    image_url = get_book_cover_path(data.title)
    return {"image_url": image_url}

@app.post("/speak")
def speak(data: SpeechRequest):
    try:
        speak_text(data.text, voice="ro-RO-EmilNeural", rate="+10%")
        return {"status": "ok"}
    except Exception as e:
        return {"error": str(e)}