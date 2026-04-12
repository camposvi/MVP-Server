from datetime import datetime, timedelta, timezone
from typing import Annotated

import bcrypt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt
from sqlmodel import Session, select

from app.config import JWT_ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES, JWT_SECRET_KEY
from app.database import get_session
from app.models.user import User as UserRow

_bearer = HTTPBearer()

_BCRYPT_MAX_PASSWORD_BYTES = 72


def _truncate_password_for_bcrypt(plain: str) -> str:
    data = plain.encode("utf-8")
    if len(data) <= _BCRYPT_MAX_PASSWORD_BYTES:
        return plain
    return data[:_BCRYPT_MAX_PASSWORD_BYTES].decode("utf-8", errors="ignore")


def _password_bytes(plain: str) -> bytes:
    return _truncate_password_for_bcrypt(plain).encode("utf-8")


def hash_password(plain: str) -> str:
    digest = bcrypt.hashpw(_password_bytes(plain), bcrypt.gensalt(rounds=12))
    return digest.decode("ascii")


def verify_password(plain: str, hashed: str) -> bool:
    try:
        return bcrypt.checkpw(_password_bytes(plain), hashed.encode("ascii"))
    except ValueError:
        return False


def encode_token(user_id: int) -> str:
    exp = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    return jwt.encode({"sub": str(user_id), "exp": exp}, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)


def decode_user_id(token: str) -> int:
    payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=[JWT_ALGORITHM])
    sub = payload.get("sub")
    if sub is None:
        raise JWTError("missing sub")
    return int(sub)


def get_user_by_id(session: Session, user_id: int) -> UserRow | None:
    return session.get(UserRow, user_id)


def get_user_by_email(session: Session, email: str) -> UserRow | None:
    return session.exec(select(UserRow).where(UserRow.email == email)).first()


def authenticate_user(session: Session, email: str, password: str) -> UserRow | None:
    user = get_user_by_email(session, email)
    if user is None or not verify_password(password, user.password):
        return None
    return user


def get_current_user(
    creds: Annotated[HTTPAuthorizationCredentials, Depends(_bearer)],
    session: Session = Depends(get_session),
) -> UserRow:
    try:
        user_id = decode_user_id(creds.credentials)
    except (JWTError, ValueError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
        ) from None
    user = get_user_by_id(session, user_id)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User no longer exists",
        )
    return user


CurrentUser = Annotated[UserRow, Depends(get_current_user)]