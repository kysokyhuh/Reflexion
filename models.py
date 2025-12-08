import datetime as dt
from typing import Optional

from sqlmodel import SQLModel, Field


class DailyReflection(SQLModel, table=True):
    """
    Represents one day's reflection.
    For now we assume a single user, one row per day (we'll enforce that later).
    """
    id: Optional[int] = Field(default=None, primary_key=True)

    # Use 'entry_date' as the column name to avoid clashing with the 'date' type.
    entry_date: dt.date = Field(index=True)

    q1_work: str
    q2_wins: str
    q3_challenges: str
    q4_improvements: str

    created_at: dt.datetime = Field(default_factory=dt.datetime.utcnow)
    updated_at: dt.datetime = Field(default_factory=dt.datetime.utcnow)

class WeeklySummary(SQLModel, table=True):
    """
    Stores one weekly digest generated from reflections.
    We’ll aim for one row per week_start.
    """
    id: Optional[int] = Field(default=None, primary_key=True)

    week_start: dt.date = Field(index=True)
    week_end: dt.date

    # For now we just store raw markdown/text from the summarizer/LLM.
    raw_summary: str

    created_at: dt.datetime = Field(default_factory=dt.datetime.utcnow)
