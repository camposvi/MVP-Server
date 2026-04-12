from datetime import datetime

from pydantic import ConfigDict
from sqlmodel import SQLModel


class ProductCreate(SQLModel):
    """Body for POST /products — only these fields are accepted."""

    type: str
    description: str
    value: float
    quantity: int


class ProductOut(SQLModel):
    """Product returned by the API (distinct name from ORM ``Product`` to avoid session bugs)."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    type: str
    description: str
    value: float
    quantity: int
    created_by: int
    created_at: datetime
    updated_at: datetime