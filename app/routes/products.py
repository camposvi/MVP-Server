"""
Product CRUD for the authenticated user.

Every handler requires a valid JWT (authentication).
Create/list are scoped to the current user; delete also checks ownership (authorization).
"""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, status
from sqlmodel import Session, select

from app.database import get_session
from app.models.product import Product as ProductRow
from app.schemas.product import ProductCreate, ProductOut
from app.security import CurrentUser

router = APIRouter(prefix="/products", tags=["products"])


@router.post("", response_model=ProductOut, status_code=status.HTTP_201_CREATED)
def create_product(
    payload: ProductCreate,
    current_user: CurrentUser,
    session: Session = Depends(get_session),
) -> ProductRow:
    """Create a product owned by the authenticated user."""
    db_product = ProductRow(
        type=payload.type,
        description=payload.description,
        value=payload.value,
        quantity=payload.quantity,
        created_by=current_user.id,
    )
    session.add(db_product)
    session.commit()
    session.refresh(db_product)
    return db_product


@router.get("", response_model=list[ProductOut])
def list_products(
    current_user: CurrentUser,
    session: Session = Depends(get_session),
) -> list[ProductRow]:
    """List products created by the authenticated user only."""
    statement = select(ProductRow)
    return list(session.exec(statement).all())


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(
    product_id: Annotated[int, Path(ge=1, description="Numeric product primary key")],
    current_user: CurrentUser,
    session: Session = Depends(get_session),
) -> None:
    """Delete one product if it exists and belongs to the authenticated user."""
    db_product = session.get(ProductRow, product_id)
    if db_product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with id {product_id} not found",
        )

    if db_product.created_by != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not allowed to delete this product",
        )

    session.delete(db_product)
    session.commit()