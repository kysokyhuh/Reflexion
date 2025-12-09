from pydantic import BaseModel


class TodayReflectionPayload(BaseModel):
    q1_work: str
    q2_wins: str
    q3_challenges: str
    q4_improvements: str
