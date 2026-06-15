from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from src.utils.pydantic_settings import settings

base = declarative_base()

engine = create_engine(url=settings.DB_URL)
sessionLocal = sessionmaker(bind=engine)

def get_db():
    session = sessionLocal()
    try:
        yield session
    finally:
        session.close()    