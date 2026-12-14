
from pathlib import Path

from sqlalchemy import create_engine , event
from sqlalchemy.orm import sessionmaker, DeclarativeBase


# Find the project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Create the database directory if it does not exist
DATABASE_DIR = BASE_DIR / "database"
DATABASE_DIR.mkdir(parents=True, exist_ok=True)

# Define the SQLite database file location
DATABASE_PATH = DATABASE_DIR / "checkpoint.db"

# Create the database connection URL
DATABASE_URL = f"sqlite:///{DATABASE_PATH.as_posix()}"


# Create the SQLAlchemy engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

@event.listens_for(engine, "connect")
def enable_foreign_keys(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


# Create a session factory
SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False
)


# Base class for all database models
class Base(DeclarativeBase):
    pass


# Database session dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
