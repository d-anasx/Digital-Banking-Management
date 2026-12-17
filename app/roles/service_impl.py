from sqlalchemy.orm import Session

from app.roles.service import RoleService
from app.roles.repository import RoleRepository
from app.roles.schemas import RoleCreate, RoleResponse
from app.roles.mapper import role_create_to_model, role_to_response
from app.roles.exceptions import (RoleNotFoundException, RoleAlreadyExistsException)


class RoleServiceImpl(RoleService):
    def __init__(self, db : Session):
        self.db = db
        self.repository  = RoleRepository(db)
        
    def create_role(self, role_data : RoleCreate) -> RoleResponse:
        
        existing_role = self.repository.get_by_name(role_data.nom)
        
        if existing_role:
            raise RoleAlreadyExistsException (
                f"Role {role_data.nom} already exists"
            )
        
        try:
            role_model = role_create_to_model(role_data)
            created_role = self.repository.create(role_model)
            self.db.commit()
            
            return role_to_response(created_role)
        
        except Exception:
            self.db.rollback()
            raise
        
    def get_role_by_id(self, role_id : int) -> RoleResponse:
        
        role = self.repository.get_by_id(role_id)
        if role is None:
            raise RoleNotFoundException(f"Role with id {role_id} was not found")
        
        return role_to_response(role)
    
    def get_roles(self) -> list[RoleResponse]:
        roles = self.repository.get_all()
        
        return[
            role_to_response(role)
            for role in roles
        ]
        
        
        