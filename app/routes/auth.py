"""
Authentication routes.

POST /login is intentionally public: it issues a JWT after validating credentials.
"""

from fastapi import APIRouter, Depends, HTTPException, status, Form
from sqlmodel import Session
from pydantic import EmailStr

from app.database import get_session
from app.schemas.user import Token
from app.security import authenticate_user, encode_token

router = APIRouter(tags=["auth"])


@router.post("/login", response_model=Token)
def login(
    email: EmailStr = Form(..., description="Account email"),
    password: str = Form(
        ...,
        min_length=1,
        max_length=500,
        json_schema_extra={"format": "password"},
        description="Account password",
    ),
    session: Session = Depends(get_session),
) -> Token:
    """Validate credentials. Form fields so Swagger shows a masked password input."""
    user = authenticate_user(session, str(email), password)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Wrong email or password",
        )
    return Token(access_token=encode_token(user.id))