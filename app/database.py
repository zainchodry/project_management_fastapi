from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import create_engine
from app.config import settings
import os

Base = declarative_base()

engine = create_engine(settings.SQLALCHEMY_DATABASE_URI, connect_args={"check_same_thread":False})

SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
