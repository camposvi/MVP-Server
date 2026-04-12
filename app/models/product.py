
from datetime import datetime, timezone
from sqlmodel import Field, SQLModel


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)

class ProductBase(SQLModel):
    type: str
    description: str
    value: float
    quantity: int


class Product(ProductBase, table = True):
    """Single API shape for products: create body and list/detail responses."""

    id: int | None = Field(default = None, primary_key = True)
    created_by: int = Field(foreign_key = "user.id")
    created_at: datetime = Field(default_factory = _utc_now)
    updated_at: datetime = Field(default_factory = _utc_now)
