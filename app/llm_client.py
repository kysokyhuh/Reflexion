import os
import datetime as dt
from typing import Iterable

from dotenv import load_dotenv
from openai import OpenAI

from .models import DailyReflection

# Load .env so OPENAI_API_KEY is visible as an environment variable
load_dotenv()

# Read API key from env and log a short prefix
api_key = os.getenv("OPENAI_API_KEY")
if api_key:
    print(f"Using OPENAI_API_KEY prefix (llm_client): {api_key[:7]}...")
else:
    print(
        "WARNING: OPENAI_API_KEY is not set – LLM summaries will fall back to the stub."
    )

# Only construct a client when we actually have a key
client = OpenAI(api_key=api_key) if api_key else None


def _format_reflection(r: DailyReflection) -> str:
    """Turn one DailyReflection row into a compact text block."""
    return (
        f"Date: {r.entry_date.isoformat()}\n"
        f"Worked on: {r.q1_work}\n"
        f"Wins: {r.q2_wins}\n"
        f"Challenges: {r.q3_challenges}\n"
        f"Improvements: {r.q4_improvements}\n"
    )


def generate_weekly_summary_llm(
    reflections: Iterable[DailyReflection],
    week_start: dt.date,
    week_end: dt.date,
) -> str:
    """
    Call the OpenAI Chat Completions API to generate a weekly summary in markdown.
    Returns markdown string with exactly:
    - ## Highlights
    - ## Challenges
    - ## Experiments for next week
    """
    reflections = list(reflections)
    if not reflections:
        raise ValueError("No reflections provided to summarize.")

    if client is None:
        # This gets caught in summarizer.py and triggers the stub
        raise RuntimeError("OPENAI_API_KEY not configured; cannot call LLM.")

    reflections_text = "\n\n".join(_format_reflection(r) for r in reflections)

    prompt = f"""
You are a friendly, concise reflection coach.

Summarize this week for the user **in Markdown**, using exactly these three sections,
in this order, with bullet points under each:

## Highlights
## Challenges
## Experiments for next week

Guidelines:
- Be supportive but not cheesy.
- Use 2–4 bullets per section.
- Be specific and concrete, referring to what actually happened.
- In "Experiments for next week", propose small, realistic actions, not vague advice.

Week covered: {week_start.isoformat()} → {week_end.isoformat()}

Here are the daily reflections (one block per day):

{reflections_text}
""".strip()

    print(
        f"[llm_client] Calling OpenAI for weekly summary "
        f"({week_start.isoformat()} → {week_end.isoformat()}) "
        f"with {len(reflections)} reflections…"
    )

    # Use the standard Chat Completions endpoint
    model_name = os.getenv("REFLEXION_MODEL", "gpt-4o-mini")
    response = client.chat.completions.create(
        model=model_name,
        messages=[
            {"role": "user", "content": prompt},
        ],
    )

    text = response.choices[0].message.content
    print("[llm_client] LLM summary generated successfully.")
    return text
