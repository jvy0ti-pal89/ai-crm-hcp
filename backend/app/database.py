import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://neondb_owner:npg_a1Iqh9JQGnLY@ep-blue-water-atwuylu7-pooler.c-9.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require",
)

# Using synchronous SQLAlchemy engine for simplicity in the scaffold
engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
