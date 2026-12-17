from fastapi import APIRouter, Depends, status

from app.roles.schemas import RoleCreate, RoleResponse
from app.roles.service import RoleService
from app.roles.dependencies import get_role_service


router = APIRouter(
    prefix="/roles",
    tags=["Roles"]
)

@router.post(
    "/",
    response_model=RoleResponse,
    status_code=status.HTTP_201_CREATED
)
def create_role(
    role_data: RoleCreate,
    service : RoleService = Depends(get_role_service)
):
    return service.create_role(role_data)



@router.get(
    "/",
    response_model=list[RoleResponse]
)
def get_roles(
    service : RoleService = Depends(get_role_service)
):
    return service.get_roles()


@router.get(
    "/{role_id}",
    response_model=RoleResponse
)
def get_role_by_id(
    role_id:int ,
    service: RoleService = Depends(get_role_service)
):
    return service.get_role_by_id(role_id)