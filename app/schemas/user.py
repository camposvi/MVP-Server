from datetime import date, datetime

from pydantic import ConfigDict, EmailStr, Field
from sqlmodel import SQLModel


class UserCreate(SQLModel):
    """Body for POST /users — only these fields are accepted."""

    name: str
    email: EmailStr
    password: str = Field(
        json_schema_extra={"format": "password"}
    )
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
    email: EmailStr
    password: str = Field(
        json_schema_extra={"format": "password"}
    )


class Token(SQLModel):
    access_token: str
    token_type: str = "bearer"