import asyncio
import tempfile
import edge_tts
from pydub import AudioSegment
from pydub.playback import play
from pydub.utils import which
import os

# Config ffmpeg pentru pydub
os.environ["PATH"] += os.pathsep + r"C:\ffmpeg\bin"
AudioSegment.converter = which("ffmpeg")
AudioSegment.ffprobe = which("ffprobe")

VOICE = "ro-RO-EmilNeural"
RATE = "+10%"
PITCH = "+0Hz"
VOLUME = "+0%"

async def tts_to_mp3(text: str, voice=VOICE, rate=RATE, pitch=PITCH, volume=VOLUME) -> str:
    tts = edge_tts.Communicate(text, voice=voice, rate=rate, pitch=pitch, volume=volume)
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
    await tts.save(tmp.name)
    return tmp.name

def speak_text(text: str, voice=VOICE, rate=RATE, pitch=PITCH, volume=VOLUME):
    try:
        mp3_path = asyncio.run(tts_to_mp3(text, voice, rate, pitch, volume))
        audio = AudioSegment.from_file(mp3_path, format="mp3")
        play(audio)
    except Exception as e:
        print(f"❌ Eroare la redare audio:\n{e}")
