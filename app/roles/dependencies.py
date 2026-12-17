from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.roles.service import RoleService
from app.roles.service_impl import RoleServiceImpl


def get_role_service(
    db: Session = Depends(get_db)
) -> RoleService:
    return RoleServiceImpl(db)