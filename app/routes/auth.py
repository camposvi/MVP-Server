"""
Authentication routes.

POST /login is intentionally public: it issues a JWT after validating credentials.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from app.database import get_session
from app.schemas.user import LoginRequest, Token
from app.security import authenticate_user, encode_token

router = APIRouter(tags=["auth"])


@router.post("/login", response_model=Token)
def login(body: LoginRequest, session: Session = Depends(get_session)) -> Token:
    user = authenticate_user(session, body.email, body.password)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Wrong email or password",
        )
    return Token(access_token=encode_token(user.id))