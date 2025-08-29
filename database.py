import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# PostgreSQL-only configuration.
# Prefer environment variable DATABASE_URL; otherwise, use the inline default below.
# Format: postgresql+psycopg2://username:password@host:port/databasename
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    # EDIT THIS DEFAULT OR SET THE ENV VAR ABOVE
    "postgresql+psycopg2://postgres:2102@localhost:5432/studentdb"
)

# Create the SQLAlchemy engine for Postgres (no SQLite connect_args here)
engine = create_engine(DATABASE_URL)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Dependency for FastAPI routes


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
