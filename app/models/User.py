from datetime import datetime, date, timezone
from sqlmodel import Field, SQLModel


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)

class UserBase(SQLModel):
    name: str
    email: str = Field(unique = True)
    password: str
    birth_date: date

class User(UserBase, table = True):
    id: int | None = Field(default = None, primary_key = True)
    created_at: datetime = Field(default_factory = _utc_now)
    updated_at: datetime = Field(default_factory = _utc_now)

