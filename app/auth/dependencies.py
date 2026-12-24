from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.auth.service import AuthService
from app.auth.service_impl import AuthServiceImpl

from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jwt.exceptions import InvalidTokenError

from app.auth.exceptions import (
    InvalidTokenException,
    BlockedUserException
)
from app.core.jwt import decode_token
from app.users.service_impl import UserServiceImpl
from app.auth.exceptions import InsufficientPermissionsException

from app.roles.service_impl import RoleServiceImpl


def get_auth_service(
    db: Session = Depends(get_db)
) -> AuthService:
    return AuthServiceImpl(db)



security = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    if credentials is None:
        raise InvalidTokenException("Access token is required")

    try:
        payload = decode_token(credentials.credentials)
    except InvalidTokenError:
        raise InvalidTokenException("Invalid or expired token")

    if payload.get("type") != "access":
        raise InvalidTokenException("Access token required")

    user_id = payload.get("sub")

    if user_id is None:
        raise InvalidTokenException("Invalid token payload")

    user_service = UserServiceImpl(db)
    user = user_service.get_user_by_id(int(user_id))

    if user is None:
        raise InvalidTokenException("User not found")

    if user.status == "BLOQUE":
        raise BlockedUserException("Your account is blocked")

    return user

def require_roles(*allowed_roles: str):
    def role_checker(current_user = Depends(get_current_user), db : Session =  Depends(get_db)):
        
        role_service = RoleServiceImpl(db)
        role = role_service.get_role_by_id(current_user.id_role)
        
        if role.nom not in allowed_roles:
            raise InsufficientPermissionsException(
                "You don't have permission to access this resource"
            )
        return current_user

    return role_checker