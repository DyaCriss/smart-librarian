import speech_recognition as sr
import tempfile
import whisper
import os

LANG = "ro-RO"

def clean_text(t: str) -> str:
    t = " ".join(t.strip().split())
    if not t:
        return t
    t = t[0].upper() + t[1:]
    if t[-1] not in ".!?…":
        t += "."
    return t

def transcribe_voice_input() -> str:
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source)
        print("🎤 Ascult... vorbește acum.")
        try:
            audio = r.listen(source, timeout=8)
        except Exception as e:
            return f"⛔ Eroare microfon: {e}"

    try:
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
            f.write(audio.get_wav_data())
            audio_path = f.name

        model = whisper.load_model("base")
        result = model.transcribe(audio_path, language=LANG.split("-")[0])
        return clean_text(result.get("text", ""))
    except Exception as e:
        return f"⛔ Whisper a eșuat: {e}"
