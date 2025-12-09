from sqlmodel import SQLModel, create_engine, Session

from .models import DailyReflection, WeeklySummary  # noqa: F401


DATABASE_URL = "sqlite:///./reflexion.db"

engine = create_engine(DATABASE_URL, echo=True)


def init_db() -> None:
    SQLModel.metadata.create_all(bind=engine)


def get_session():
    """
    FastAPI dependency that provides a DB session
    and ensures it's closed after the request.
    """
    session = Session(engine)
    try:
        yield session
    finally:
        session.close()
