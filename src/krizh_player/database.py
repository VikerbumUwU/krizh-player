from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from krizh_player.config import settings

connect_args = {"check_same_thread": False} if settings.database_url.startswith("sqlite") else {}

engine = create_engine(
    url=settings.database_url,
    connect_args=connect_args,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db() -> None:
    # Import models so they are registered in Base.metadata.
    from krizh_player.models import entry, playlist, snapshot, track, track_snapshot  # noqa: F401

    Base.metadata.create_all(bind=engine)
