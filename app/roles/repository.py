
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.roles.models import Role

class RoleRepository:
    
    def __init__(self, db : Session):
        self.db = db
    
    def create(self, role:Role) -> Role:
        self.db.add(role)
        self.db.flush()
        self.db.refresh(role)
        return role
    
    def get_by_id(self, role_id:int ) -> Role | None :
        stmt = select(Role).where(Role.id == role_id)
        return self.db.scalar(stmt)
    
    def get_all(self) -> list[Role] :
        stmt = select(Role).order_by(Role.id)
        return list(self.db.scalars(stmt).all())
    
    def get_by_name(self, role_name : str ) -> Role | None:
        stmt = select(Role).where(Role.nom == role_name)
        return self.db.scalar(stmt)
    
    