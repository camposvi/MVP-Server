from sqlmodel import SQLModel, create_engine, Session
from typing import Generator

from app.models.user import User
from app.models.product import Product

DATABASE_URL = "sqlite:///./database.db"

engine = create_engine(DATABASE_URL, echo=True)

def init_db():
    SQLModel.metadata.create_all(engine)

def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session