import datetime as dt

from fastapi import FastAPI, Depends, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlmodel import Session, select

from database import get_session
from models import DailyReflection, WeeklySummary
from schemas import TodayReflectionPayload
from utils import get_week_bounds
from summarizer import build_stub_weekly_summary
from llm_client import generate_weekly_summary_llm



# This is the FastAPI application instance.
# Uvicorn will run this "app" when we start the server.
app = FastAPI(title="Reflexion")
templates = Jinja2Templates(directory="templates")



@app.get("/")
def read_root():
    """
    Simple root endpoint.
    For now it just returns a JSON message.
    """
    return {"message": "Welcome to Reflexion – your daily reflection companion."}


@app.get("/ping")
def ping():
    """
    Small health-check endpoint.
    Useful to see that the server is alive.
    """
    return {"status": "ok"}

@app.get("/api/today")
def get_today_reflection(session: Session = Depends(get_session)):
    """
    Return today's reflection if it exists, otherwise null.
    """
    today = dt.date.today()
    stmt = select(DailyReflection).where(DailyReflection.entry_date == today)
    reflection = session.exec(stmt).first()
    return reflection


@app.post("/api/today")
def upsert_today_reflection(
    payload: TodayReflectionPayload,
    session: Session = Depends(get_session),
):
    """
    Create or update today's reflection.
    If a reflection for today exists, update it.
    Otherwise, create a new one.
    """
    today = dt.date.today()

    stmt = select(DailyReflection).where(DailyReflection.entry_date == today)
    reflection = session.exec(stmt).first()

    now = dt.datetime.utcnow()

    if reflection is None:
        # Create new reflection for today
        reflection = DailyReflection(
            entry_date=today,
            q1_work=payload.q1_work,
            q2_wins=payload.q2_wins,
            q3_challenges=payload.q3_challenges,
            q4_improvements=payload.q4_improvements,
            created_at=now,
            updated_at=now,
        )
        session.add(reflection)
    else:
        # Update existing reflection
        reflection.q1_work = payload.q1_work
        reflection.q2_wins = payload.q2_wins
        reflection.q3_challenges = payload.q3_challenges
        reflection.q4_improvements = payload.q4_improvements
        reflection.updated_at = now

    session.commit()
    session.refresh(reflection)
    return reflection

@app.get("/today", response_class=HTMLResponse)
def get_today_page(
    request: Request,
    session: Session = Depends(get_session),
):
    """
    Render the HTML form for today's reflection.
    Prefill if a reflection already exists for today.
    Also show this week's summary if it exists.
    """
    today = dt.date.today()

    # Today's reflection
    stmt = select(DailyReflection).where(DailyReflection.entry_date == today)
    reflection = session.exec(stmt).first()

    # This week's summary (if generated)
    week_start, week_end = get_week_bounds(today)
    summary_stmt = select(WeeklySummary).where(
        WeeklySummary.week_start == week_start
    )
    weekly_summary = session.exec(summary_stmt).first()

    context = {
        "request": request,
        "today": today.isoformat(),
        "reflection": reflection,
        "week_start": week_start,
        "week_end": week_end,
        "weekly_summary": weekly_summary,
    }
    return templates.TemplateResponse("today.html", context)

@app.post("/today")
def post_today_page(
    request: Request,
    q1_work: str = Form(...),
    q2_wins: str = Form(...),
    q3_challenges: str = Form(...),
    q4_improvements: str = Form(...),
    session: Session = Depends(get_session),
):
    """
    Handle form submission from the Today page.
    Upsert today's reflection, then redirect back to GET /today.
    """
    today = dt.date.today()

    stmt = select(DailyReflection).where(DailyReflection.entry_date == today)
    reflection = session.exec(stmt).first()

    now = dt.datetime.utcnow()

    if reflection is None:
        reflection = DailyReflection(
            entry_date=today,
            q1_work=q1_work,
            q2_wins=q2_wins,
            q3_challenges=q3_challenges,
            q4_improvements=q4_improvements,
            created_at=now,
            updated_at=now,
        )
        session.add(reflection)
    else:
        reflection.q1_work = q1_work
        reflection.q2_wins = q2_wins
        reflection.q3_challenges = q3_challenges
        reflection.q4_improvements = q4_improvements
        reflection.updated_at = now

    session.commit()

    # Redirect to GET /today so the browser shows the saved state
    return RedirectResponse(url="/today?saved=1", status_code=303)

@app.get("/history/days", response_class=HTMLResponse)
def list_reflection_days(
    request: Request,
    session: Session = Depends(get_session),
):
    """
    Show all days that have a reflection, newest first.
    """
    stmt = select(DailyReflection).order_by(DailyReflection.entry_date.desc())
    reflections = session.exec(stmt).all()

    context = {
        "request": request,
        "reflections": reflections,
    }
    return templates.TemplateResponse("history_days.html", context)

@app.get("/history/days/{entry_date}", response_class=HTMLResponse)
def view_reflection_day(
    entry_date: str,
    request: Request,
    session: Session = Depends(get_session),
):
    """
    Show a single day's reflection, read-only.
    entry_date is expected as 'YYYY-MM-DD'.
    """
    try:
        day = dt.date.fromisoformat(entry_date)
    except ValueError:
        # Invalid date format; simple 404-ish response
        return HTMLResponse(content="Invalid date format.", status_code=400)

    stmt = select(DailyReflection).where(DailyReflection.entry_date == day)
    reflection = session.exec(stmt).first()

    if reflection is None:
        return HTMLResponse(content="No reflection for this date.", status_code=404)

    context = {
        "request": request,
        "reflection": reflection,
        "entry_date": entry_date,
    }
    return templates.TemplateResponse("day_detail.html", context)


@app.get("/history/weeks", response_class=HTMLResponse)
def list_week_summaries(
    request: Request,
    session: Session = Depends(get_session),
):
    """
    Show all weeks that have a weekly summary, newest first.
    """
    stmt = (
        select(WeeklySummary)
        .order_by(WeeklySummary.week_start.desc())
    )
    weeks = session.exec(stmt).all()

    context = {
        "request": request,
        "weeks": weeks,
    }
    return templates.TemplateResponse("history_weeks.html", context)


@app.get("/api/week")
def get_week_data(
    date_str: str | None = None,
    session: Session = Depends(get_session),
):
    """
    Return reflections and summary for the week containing the given date.
    - If date_str is missing, use today's date.
    - date_str, if provided, should be 'YYYY-MM-DD'.
    """
    if date_str is None:
        target_date = dt.date.today()
    else:
        try:
            target_date = dt.date.fromisoformat(date_str)
        except ValueError:
            return {"error": "Invalid date format. Use YYYY-MM-DD."}

    week_start, week_end = get_week_bounds(target_date)

    # Fetch all reflections in this week (inclusive)
    stmt = (
        select(DailyReflection)
        .where(DailyReflection.entry_date >= week_start)
        .where(DailyReflection.entry_date <= week_end)
        .order_by(DailyReflection.entry_date)
    )
    reflections = session.exec(stmt).all()

    # Check if we already have a weekly summary
    summary_stmt = select(WeeklySummary).where(
        WeeklySummary.week_start == week_start
    )
    weekly_summary = session.exec(summary_stmt).first()

    return {
        "week_start": week_start,
        "week_end": week_end,
        "reflections": reflections,
        "weekly_summary": weekly_summary,
    }

@app.get("/weekly", response_class=HTMLResponse)
def weekly_review_page(
    request: Request,
    date_str: str | None = None,
    saved: int | None = None,
    session: Session = Depends(get_session),
):
    """
    Show the weekly review page for the week containing the given date.
    If date_str is not provided, use today's date.
    """
    if date_str is None:
        target_date = dt.date.today()
    else:
        try:
            target_date = dt.date.fromisoformat(date_str)
        except ValueError:
            return HTMLResponse(content="Invalid date format.", status_code=400)

    week_start, week_end = get_week_bounds(target_date)

    # Reflections for that week
    stmt = (
        select(DailyReflection)
        .where(DailyReflection.entry_date >= week_start)
        .where(DailyReflection.entry_date <= week_end)
        .order_by(DailyReflection.entry_date)
    )
    reflections = session.exec(stmt).all()

    # Existing weekly summary (if any)
    summary_stmt = select(WeeklySummary).where(
        WeeklySummary.week_start == week_start
    )
    weekly_summary = session.exec(summary_stmt).first()

    context = {
        "request": request,
        "week_start": week_start,
        "week_end": week_end,
        "reflections": reflections,
        "weekly_summary": weekly_summary,
        "can_generate": bool(reflections and weekly_summary is None),
        "saved": bool(saved),
    }
    return templates.TemplateResponse("weekly_review.html", context)

@app.post("/weekly/generate")
def generate_weekly_summary(
    week_start_str: str = Form(...),
    session: Session = Depends(get_session),
):
    """
    Generate (or regenerate) the weekly summary for a given week_start
    using the stub summarizer, then redirect back to /weekly.
    """
    try:
        week_start = dt.date.fromisoformat(week_start_str)
    except ValueError:
        return HTMLResponse(content="Invalid week_start.", status_code=400)

    week_start_norm, week_end = get_week_bounds(week_start)

    # Fetch reflections in that week
    stmt = (
        select(DailyReflection)
        .where(DailyReflection.entry_date >= week_start_norm)
        .where(DailyReflection.entry_date <= week_end)
        .order_by(DailyReflection.entry_date)
    )
    reflections = session.exec(stmt).all()

    if not reflections:
        # Nothing to summarize; just bounce back
        return RedirectResponse(
            url=f"/weekly?date_str={week_start_norm.isoformat()}",
            status_code=303,
        )
     # Try LLM first; fall back to stub on error.
    try:
        raw_summary = generate_weekly_summary_llm(
            reflections=reflections,
            week_start=week_start_norm,
            week_end=week_end,
        )
    # Log to console and fall back so the app still works.
    except Exception as e:
        print("LLM summarization failed, falling back to stub:", repr(e))
        raw_summary = build_stub_weekly_summary(
            reflections=reflections,
            week_start=week_start_norm,
            week_end=week_end,
        )


    # Upsert WeeklySummary for this week
    summary_stmt = select(WeeklySummary).where(
        WeeklySummary.week_start == week_start_norm
    )
    weekly_summary = session.exec(summary_stmt).first()

    now = dt.datetime.utcnow()

    if weekly_summary is None:
        weekly_summary = WeeklySummary(
            week_start=week_start_norm,
            week_end=week_end,
            raw_summary=raw_summary,
            created_at=now,
        )
        session.add(weekly_summary)
    else:
        weekly_summary.raw_summary = raw_summary
        weekly_summary.week_end = week_end
        # we won't touch created_at for now

    session.commit()

    return RedirectResponse(
        url=f"/weekly?date_str={week_start_norm.isoformat()}",
        status_code=303,
    )

@app.post("/weekly/update")
def update_weekly_summary(
    week_start_str: str = Form(...),
    raw_summary: str = Form(...),
    session: Session = Depends(get_session),
):
    """
    Save manual edits to the weekly summary for a given week_start.
    No AI call here – we just update the stored markdown.
    """
    try:
        week_start = dt.date.fromisoformat(week_start_str)
    except ValueError:
        return HTMLResponse(content="Invalid week_start.", status_code=400)

    week_start_norm, _ = get_week_bounds(week_start)

    # Look up the existing WeeklySummary
    stmt = select(WeeklySummary).where(WeeklySummary.week_start == week_start_norm)
    weekly_summary = session.exec(stmt).first()

    if weekly_summary is None:
        # In practice this shouldn't happen if you're editing an existing week
        return HTMLResponse(
            content="No weekly summary exists for this week.",
            status_code=404,
        )

    weekly_summary.raw_summary = raw_summary
    session.add(weekly_summary)
    session.commit()

    # Go back to the same weekly page with saved=1 flag
    return RedirectResponse(
        url=f"/weekly?date_str={week_start_norm.isoformat()}&saved=1",
        status_code=303,
    )