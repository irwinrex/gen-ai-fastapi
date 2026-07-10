from fastapi import Depends, Header
from sqlalchemy.orm import Session

from app.core.security import decode_access_token
from app.core.exceptions import UnauthorizedException
from app.db.database import get_db
from app.services.auth_service import auth_service


def get_current_user(
    authorization: str = Header(""),
    db: Session = Depends(get_db),
):
    if not authorization.startswith("Bearer "):
        raise UnauthorizedException("Missing or invalid Authorization header")
    token = authorization.removeprefix("Bearer ").strip()
    payload = decode_access_token(token)
    if payload is None:
        raise UnauthorizedException("Invalid or expired token")
    user_id = payload.get("sub")
    if not user_id:
        raise UnauthorizedException("Invalid token payload")
    user = auth_service.get_user_by_id(db, int(user_id))
    if not user:
        raise UnauthorizedException("User not found")
    return user
