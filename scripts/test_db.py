import datetime as dt

from sqlmodel import Session, select

from database import engine
from models import DailyReflection


def main() -> None:
    # 1. Insert a test reflection
    today = dt.date.today()

    test_reflection = DailyReflection(
        entry_date=today,
        q1_work="Testing database wiring",
        q2_wins="Set up SQLModel and SQLite",
        q3_challenges="Remembering to activate the venv",
        q4_improvements="Automate some setup later",
        created_at=dt.datetime.utcnow(),
        updated_at=dt.datetime.utcnow(),
    )

    with Session(engine) as session:
        session.add(test_reflection)
        session.commit()
        session.refresh(test_reflection)
        print("Inserted:", test_reflection)

        # 2. Query it back by entry_date
        stmt = select(DailyReflection).where(DailyReflection.entry_date == today)
        results = session.exec(stmt).all()
        print("Queried back:")
        for r in results:
            print(r)


if __name__ == "__main__":
    main()
