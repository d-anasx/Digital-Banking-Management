
from app.roles.models import Role
from app.roles.schemas import RoleCreate, RoleResponse

def role_create_to_model(role_data: RoleCreate) -> Role :
    return Role(
        nom = role_data.nom
    )
    
def role_to_response(role:Role) -> RoleResponse:
    return RoleResponse(
        id = role.id,
        nom = role.nom
    )