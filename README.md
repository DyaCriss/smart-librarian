# Smart Librarian

<div align="center">

**Un asistent AI conversațional inteligent care îți recomandă cărți personalizate**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)](https://fastapi.tiangolo.com)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)](https://streamlit.io)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4-orange.svg)](https://openai.com)


</div>

---

## Caracteristici principale

| **Recomandări inteligente** | **Interacțiune vocală** | **Generare imagini** |
|:---:|:---:|:---:|
| Algoritmi AI pentru sugestii personalizate | Input și output vocal complet | Coperți de cărți generate automat |

| **Căutare semantică** | **Filtru de conținut** | **API REST** |
|:---:|:---:|:---:|
| RAG cu ChromaDB pentru rezultate precise | Protecție împotriva limbajului ofensator | Backend scalabil cu FastAPI |

---

## Stack tehnologic

### Backend & AI
- **FastAPI** - Framework web modern și rapid
- **OpenAI GPT-4** - Model de limbaj pentru recomandări
- **LangChain + ChromaDB** - Căutare semantică în rezumate
- **OpenAI Embeddings** - Vectorizare pentru similitudine

### Interfață & Experiență
- **Streamlit** - Interfață web intuitivă
- **SpeechRecognition/Whisper** - Recunoaștere vocală
- **Edge TTS** - Sinteză vocală (vocea "Emil" ro-RO)
- **DALL-E/Picsum** - Generare coperți de cărți

### Securitate & Calitate
- **Filtru de limbaj** - Protecție împotriva conținutului nepotrivit
- **Gestionare sigură a cheilor API**
- **Validare input/output**

---

## Structura proiectului

```
LLMProject/
├── backend/
│   ├── main.py                 # Server FastAPI principal
│   ├── core/
│   │   ├── ChatEngine.py       # Motor de conversație AI
│   │   └── VectorStore.py      # Gestionare bază vectorială
│   ├── tools/
│   │   ├── SpeechToText.py     # Recunoaștere vocală
│   │   ├── TextToSpeech.py     # Sinteză vocală
│   │   ├── FiltruLimbaj.py     # Filtru conținut
│   │   └── image_generator.py   # Generare imagini
│   ├── book_summaries.json     # Bază de date cărți
│   └── vector_db/              # ChromaDB (generat automat)
├── frontend/
│   └── SmartLibrarianUI.py     # Interfață Streamlit
├── .env                        # Variabile de mediu
├── requirements.txt            # Dependențe Python
└── README.md                   # Acest fișier
```

---

## Ghid de instalare

### Cerințe preliminare
- **Python 3.8+**
- **Cheie API OpenAI**
- **Conexiune la internet**

### 1. Clonează repository-ul
```bash
git clone https://github.com/username/smart-librarian.git
cd smart-librarian
```

### 2. Creează mediul virtual
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# sau
venv\Scripts\activate     # Windows
```

### 3. Instalează dependențele
```bash
pip install -r requirements.txt
```

### 4. Configurează variabilele de mediu
Creează fișierul `.env` în directorul root:
```env
OPENAI_API_KEY=sk-your-openai-api-key-here
DEBUG=True
PORT=8000
```

### 5. Pornește aplicația

**Backend (Terminal 1):**
```bash
uvicorn backend.main:app --reload --port 8000
```

**Frontend (Terminal 2):**
```bash
streamlit run frontend/SmartLibrarianUI.py
```


- **Interfața web**: http://localhost:8501
- **API Docs**: http://localhost:8000/docs

---

## API Reference

### Endpoints disponibile

| Metodă | Endpoint | Descriere | Parametri |
|:------:|:---------|:----------|:----------|
| `GET` | `/health` | Status aplicație | - |
| `POST` | `/recommend` | Recomandare cărți | `{"prompt": "string"}` |
| `POST` | `/cover` | Generare copertă | `{"title": "string"}` |
| `POST` | `/speak` | Text-to-Speech | `{"text": "string"}` |

### Exemple de utilizare

<details>
<summary><strong>Recomandare de cărți</strong></summary>

```bash
curl -X POST "http://localhost:8000/recommend" \
     -H "Content-Type: application/json" \
     -d '{"prompt": "Vreau o carte de science fiction despre călătorii în timp"}'
```

**Răspuns:**
```json
{
  "recommendation": "Recomand 'Mașina timpului' de H.G. Wells...",
  "books": [
    {
      "title": "Mașina timpului",
      "author": "H.G. Wells",
      "summary": "O călătorie fascinantă în viitor...",
      "cover_url": "https://generated-cover-url.com/image.jpg"
    }
  ]
}
```
</details>

<details>
<summary><strong>Generare copertă</strong></summary>

```bash
curl -X POST "http://localhost:8000/cover" \
     -H "Content-Type: application/json" \
     -d '{"title": "Aventuri în cosmos"}'
```

**Răspuns:**
```json
{
  "cover_url": "https://image-url.com/generated-cover.jpg",
  "title": "Aventuri în cosmos"
}
```
</details>

---

## Capturi de ecran

<div align="center">

### Interfața principală
![Interfața principală](img.png)

### Conversație cu AI-ul
![Conversatie AI](img_1.png)

</div>

---




"# smart-librarian" 
