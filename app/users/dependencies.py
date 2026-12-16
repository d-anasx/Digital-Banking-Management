
from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.users.service import UserService
from app.users.service_impl import UserServiceImpl


def get_user_service(
    db: Session = Depends(get_db)
) -> UserService:

    return UserServiceImpl(db)
