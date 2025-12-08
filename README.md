# Reflexion

Reflexion is a small FastAPI app for daily journaling and weekly reviews. Log what you worked on, wins, challenges, and improvements each day; at the end of the week it can draft a summary with OpenAI (or fall back to a simple built-in summarizer).

## Run locally
- Prereq: Python 3.11+.
- Install deps: `python -m venv .venv && source .venv/bin/activate` (or `.\.venv\Scripts\activate` on Windows), then `pip install -r requirements.txt`.
- Set your `OPENAI_API_KEY` before starting the app (see below).
- Initialize the SQLite DB: `python create_db.py`.
- Start the server: `uvicorn main:app --reload` and open `http://localhost:8000/today` in the browser.

## OPENAI_API_KEY
- The app imports the OpenAI client on startup, so the key must be set even if you expect to use the stub summarizer.
- Easiest: create a `.env` file in the project root with `OPENAI_API_KEY=sk-...` (the app auto-loads it via `python-dotenv`).
- Or export it in your shell: `export OPENAI_API_KEY=sk-...` (PowerShell: `$Env:OPENAI_API_KEY="sk-..."`).
