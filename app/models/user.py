from datetime import datetime, date
from sqlmodel import Field, SQLModel
from app.config import utc_now

class UserBase(SQLModel):
    name: str
    email: str = Field(unique = True)
    password: str
    birth_date: date

class User(UserBase, table = True):
    id: int | None = Field(default = None, primary_key = True)
    created_at: datetime = Field(default_factory = utc_now)
    updated_at: datetime = Field(default_factory = utc_now)

