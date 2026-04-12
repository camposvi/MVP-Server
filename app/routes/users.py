"""
User registration.

POST /users is intentionally public (sign-up). Password is hashed before storage.
Identity for later requests is established via POST /login (JWT).
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from app.database import get_session
from app.models.user import User as UserRow
from app.schemas.user import UserCreate, UserOut
from app.security import get_user_by_email, hash_password

router = APIRouter(prefix="/users", tags=["users"])


@router.post("", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreate, session: Session = Depends(get_session)) -> UserRow:
    """Create a new user. Rejects duplicate emails (authorization of uniqueness, not JWT)."""
    if get_user_by_email(session, payload.email) is not None:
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