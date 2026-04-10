from datetime import datetime, date
from sqlmodel import Field, SQLModel

class Product(SQLModel, table = True):
    id: int | None = Field(default=None, primary_key=True)
    type: str
    description: str
    value: float
    quantity: int
    created_by: int = Field(foreign_key="user.id")
    created_at: datetime
    updated_at: datetime
    