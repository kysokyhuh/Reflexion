# Reflexion

Reflexion is a small FastAPI app for daily journaling and weekly reviews. Log what you worked on, wins, challenges, and improvements each day; generate a weekly summary with OpenAI (or fall back to a stub summarizer when no key is present).

## Run locally
1) Clone and enter the project: `git clone <your-git-url> reflexion && cd reflexion`
2) Create a virtualenv and install deps:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3) Set your environment (see `.env` example below).
4) Initialize the SQLite DB: `python create_db.py`
5) Start the server: `uvicorn main:app --reload` then open `http://localhost:8000/today`

## Environment / OpenAI
- Create a `.env` file in the project root:
  ```bash
  OPENAI_API_KEY=sk-...
  REFLEXION_MODEL=gpt-4o-mini
  ```
  The model line is optional; it defaults to `gpt-4o-mini`.
- Or export in your shell instead of using `.env`:
  - macOS/Linux: `export OPENAI_API_KEY=sk-...`
  - PowerShell: `$Env:OPENAI_API_KEY="sk-..."`
- If `OPENAI_API_KEY` is missing, the app prints a warning and automatically uses the stub summarizer. You can keep using /today and /weekly in stub mode with no API calls.
