import datetime as dt


def get_week_bounds(target_date: dt.date) -> tuple[dt.date, dt.date]:
    """
    Given any date, return (week_start, week_end) where:
    - week_start is Monday
    - week_end is Sunday
    """
    # weekday(): Monday=0, Sunday=6
    weekday_index = target_date.weekday()
    week_start = target_date - dt.timedelta(days=weekday_index)
    week_end = week_start + dt.timedelta(days=6)
    return week_start, week_end
