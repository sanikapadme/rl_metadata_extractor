# RL Metadata Extractor

An AI-powered metadata extractor that supports text, transcript, and image URL inputs. Uses NLP, sentiment analysis, zero-shot classification, and image captioning to extract relevant metadata like tags, sentiment, language, and more.

## Features

-  Text & transcript analysis (tags, sentiment, language, entities)
- Image URL analysis using BLIP captioning + tagging
-  Feedback system to improve tag prediction (Reinforcement Learning style)
-  Simple HTML interface for interaction
-  FastAPI-based backend

## Tech Stack

- Python 3.10+
- FastAPI
- Hugging Face Transformers
- spaCy (with `en_core_web_sm`)
- PIL (Pillow)
- BLIP (for image captioning)

## Setup Instructions

1. **Clone the repo:**

```bash
git clone https://github.com/yourusername/rl_metadata_agent.git
cd rl_metadata_agent
```

2. **Create virtual environment (recommended):**

```bash
python -m venv venv
source venv/bin/activate  # on Windows: venv\Scripts\activate
```

3. **Install dependencies:**

```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

4. **Run the app:**

```bash
uvicorn app.main:app --reload
```

5. **Open browser:**
Go to [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## Project Structure

```
rl_metadata_agent/
│
├── app/
│   ├── extractor.py           # Core metadata extraction logic
│   ├── feedback_store.py      # Feedback tracking and storing
│   ├── feedback_memory.json   # Memory (RL-like tagging learning)
│   ├── rl_agent.py            # Optional RL agent code
│   ├── models.py              # Custom models if any
│   ├── templates/
│   │   └── index.html         # Frontend interface
│   └── main.py                # FastAPI app entry
│
├── cache/
│   └── feedback.json          # Runtime feedback storage
│
├── requirements.txt
├── README.md
└── venv/                     # (virtual environment)
```

## Sample Usage

**Text example:**
```
"Python is a versatile programming language often used in AI, ML, and data science."
```

**Image URL:**
```
https://upload.wikimedia.org/wikipedia/commons/9/9a/Pug_600.jpg
```



