from datetime import datetime, date
from sqlmodel import Field, SQLModel

class User(SQLModel, table = True):
    id: int | None = Field(default = None, primary_key=True)
    name: str
    email: str
    password: str
    birth_date: date
    created_at: datetime
    updated_at: datetime