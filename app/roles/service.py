from abc import ABC, abstractmethod

from app.roles.schemas import RoleCreate, RoleResponse

class RoleService(ABC):
    @abstractmethod
    def create_role(self, role_data: RoleCreate) ->  RoleResponse:
        pass
    
    @abstractmethod
    def get_role_by_id(self, role_id: int) -> RoleResponse:
        pass

    @abstractmethod
    def get_roles(self) -> list[RoleResponse]:
        pass