from datetime import date, datetime

from pydantic import ConfigDict
from sqlmodel import SQLModel


class UserCreate(SQLModel):
    """Body for POST /users — only these fields are accepted."""

    name: str
    email: str
    password: str
    birth_date: date


class UserOut(SQLModel):
    """User returned by the API (distinct name from ORM ``User``; no password)."""

    model_config = ConfigDict(from_attributes=True, extra="ignore")

    id: int
    name: str
    email: str
    birth_date: date
    created_at: datetime
    updated_at: datetime


class LoginRequest(SQLModel):
    email: str
    password: str


class Token(SQLModel):
    access_token: str
    token_type: str = "bearer"