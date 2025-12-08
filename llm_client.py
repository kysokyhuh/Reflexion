import os
import datetime as dt
from typing import Iterable

from dotenv import load_dotenv
from openai import OpenAI

from models import DailyReflection


# Load environment variables from .env
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError("OPENAI_API_KEY is not set. Check your .env file.")

print("Using OPENAI_API_KEY prefix:", api_key[:10])

client = OpenAI(api_key=api_key)

# client = OpenAI()

SYSTEM_PROMPT = """
You are an assistant that summarizes a person's week based on their daily reflections.

Your job:
- Identify key wins and progress.
- Identify main challenges and blockers.
- Notice patterns or themes in mood, energy, or behavior.
- Propose exactly 3 concrete, realistic experiments for next week.

Tone:
- Supportive, concise, practical.
- Assume this is just for the user (no need to be formal).
"""

def build_weekly_input_text(
    reflections: Iterable[DailyReflection],
    week_start: dt.date,
    week_end: dt.date,
) -> str:
    """
    Flatten the week's reflections into a text block we feed as the user message.
    """
    reflections = list(reflections)

    lines: list[str] = []
    lines.append(f"Week range: {week_start} to {week_end}")
    lines.append("")
    lines.append("Here are the daily reflections for this week:")
    lines.append("")

    for r in reflections:
        lines.append(f"Date: {r.entry_date}")
        lines.append(f"- Worked on: {r.q1_work}")
        lines.append(f"- Wins: {r.q2_wins}")
        lines.append(f"- Challenges: {r.q3_challenges}")
        lines.append(f"- Improvements: {r.q4_improvements}")
        lines.append("")

    lines.append("""
Please respond in markdown with this structure:

# Weekly Review

## Highlights
- ...

## Challenges / Blockers
- ...

## Patterns & Themes
- ...

## Experiments for Next Week
1. ...
2. ...
3. ...
""".strip())

    return "\n".join(lines)


def generate_weekly_summary_llm(
    reflections: Iterable[DailyReflection],
    week_start: dt.date,
    week_end: dt.date,
) -> str:
    """
    Call the OpenAI API to generate a weekly summary in markdown.
    """
    reflections = list(reflections)
    if not reflections:
        raise ValueError("No reflections provided to summarize.")

    # Build a simple text block with the week’s reflections
    lines: list[str] = []
    for r in reflections:
        lines.append(f"Date: {r.entry_date.isoformat()}")
        lines.append(f"Worked on: {r.q1_work}")
        lines.append(f"Wins: {r.q2_wins}")
        lines.append(f"Challenges: {r.q3_challenges}")
        lines.append(f"Improvements: {r.q4_improvements}")
        lines.append("")  # blank line between days

    reflections_text = "\n".join(lines)

    prompt = f"""
You are a reflection coach helping a single user review their week.

Week range: {week_start.isoformat()} to {week_end.isoformat()}.

Here are their daily reflections:

{reflections_text}

Please produce a concise markdown weekly review with sections:

# Weekly Summary (YYYY-MM-DD → YYYY-MM-DD)

## Highlights
- bullet points...

## Challenges
- bullet points...

## Experiments for next week
- 3 concrete, actionable experiments the user can try next week.

Keep it friendly, practical, and specific to what they wrote.
"""

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt,
        max_output_tokens=800,
    )

    # This uses the new Responses API helper to get the text. 
    return response.output_text

