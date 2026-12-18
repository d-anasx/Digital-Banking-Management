from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.users.service import UserService
from app.users.dependencies import get_user_service

from app.roles.service import RoleService
from app.roles.dependencies import get_role_service

from app.accounts.service import AccountService
from app.accounts.service_impl import AccountServiceImpl


def get_account_service(
    db: Session = Depends(get_db),
    user_service: UserService = Depends(get_user_service),
    role_service: RoleService = Depends(get_role_service)
) -> AccountService:

    return AccountServiceImpl(
        db=db,
        user_service=user_service,
        role_service=role_service
    )