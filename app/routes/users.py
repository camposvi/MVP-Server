"""
User registration.

POST /users is intentionally public (sign-up). Password is hashed before storage.
Identity for later requests is established via POST /login (JWT).
"""

from datetime import date

from fastapi import APIRouter, Depends, Form, HTTPException, status
from pydantic import EmailStr
from sqlmodel import Session

from app.database import get_session
from app.models.user import User as UserRow
from app.schemas.user import UserCreate, UserOut
from app.security import get_user_by_email, hash_password

router = APIRouter(prefix="/users", tags=["users"])


@router.post("", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def create_user(
    name: str = Form(..., min_length=1, max_length=200, description="Display name"),
    email: EmailStr = Form(..., description="Unique email"),
    password: str = Form(
        ...,
        min_length=1,
        max_length=500,
        json_schema_extra={"format": "password"},
        description="Plain password (hashed before storage)",
    ),
    birth_date: date = Form(..., description="Birth date (YYYY-MM-DD)"),
    session: Session = Depends(get_session),
) -> UserRow:
    """Create a new user. Form fields so Swagger shows a masked password input."""
    payload = UserCreate(
        name=name,
        email=email,
        password=password,
        birth_date=birth_date,
    )

    if get_user_by_email(session, str(payload.email)) is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered",
        )

    db_user = UserRow(
        name=payload.name,
        email=str(payload.email),
        password=hash_password(payload.password),
        birth_date=payload.birth_date,
    )
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user