import datetime as dt
import os


def get_week_bounds(target_date: dt.date) -> tuple[dt.date, dt.date]:
    """
    Return (week_start, week_end) for the week containing target_date.

    Controlled by env var WEEK_START:
    - "monday" (default)
    - "sunday"
    """
    week_start_setting = os.getenv("WEEK_START", "monday").lower()
    if week_start_setting not in ("monday", "sunday"):
        week_start_setting = "monday"

    weekday = target_date.weekday()  # Monday=0 .. Sunday=6

    if week_start_setting == "monday":
        # Monday-based week: subtract weekday days
        delta_to_start = weekday
    else:  # sunday
        # Sunday-based week: treat Sunday as day 0
        delta_to_start = (weekday + 1) % 7

    start = target_date - dt.timedelta(days=delta_to_start)
    end = start + dt.timedelta(days=6)
    return start, end
