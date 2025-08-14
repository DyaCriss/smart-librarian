import streamlit as st
import re
import os , sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import requests
from backend.tools.SpeechToText import transcribe_voice_input
from backend.tools.TextToSpeech import speak_text
from backend.tools.FiltruLimbaj import get_bad_words_list

BACKEND_URL = "http://localhost:8000/recommend"

def is_inappropriate(text: str) -> bool:
    bad_words = get_bad_words_list()
    return any(word in text.lower() for word in bad_words)

def main():
    st.set_page_config(page_title="📚 Smart Librarian", layout="centered")
    st.title("📚 Smart Librarian")
    st.caption("Recomandări de cărți bazate pe ceea ce spui sau scrii")

    use_voice = st.checkbox("🎤 Introdu voce")
    use_audio = st.checkbox("🔊 Redă cu voce")
    st.divider()

    prompt = ""
    if use_voice:
        st.info("🎙️ Ascult... vorbește acum.")
        prompt = transcribe_voice_input()

    prompt = st.text_area("📥 Întrebare (voce sau tastat):", value=prompt)

    if prompt and prompt.strip():
        if is_inappropriate(prompt):
            st.warning("⚠️ Te rugăm să reformulezi fără cuvinte ofensatoare.")
            if use_audio:
                speak_text(
                    "Te rugăm să folosești un limbaj adecvat.",
                    voice="ro-RO-EmilNeural",
                    rate="+10%"
                )
            return

        with st.spinner("🔍 Trimit cererea către backend..."):
            try:
                response = requests.post(BACKEND_URL, json={"prompt": prompt})
                data = response.json()
            except Exception as e:
                st.error(f"❌ Eroare la conectarea cu backendul: {e}")
                return

        if "error" in data:
            st.warning(data["error"])
            return

        # ✅ Afișează rezultatul
        st.markdown(f"### 📖 Recomandare: {data['response']}")
        st.markdown("#### 📚 Rezumat detaliat:")
        st.write(data['summary'])

        if "image_url" in data:
            st.image(data["image_url"], caption=f"🖼️ Copertă pentru: {data.get('title', 'carte')}", use_column_width=True)

        if use_audio:
            with st.spinner("🔊 Emil îți citește recomandarea..."):
                speak_text(
                    data['response'] + " " + data['summary'],
                    voice="ro-RO-EmilNeural",
                    rate="+10%"
                )

if __name__ == "__main__":
    main()
