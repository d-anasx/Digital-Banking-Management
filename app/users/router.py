from fastapi import APIRouter, Depends, Query, status

from app.users.schemas import (
    UserCreate,
    UserResponse,
    UserPage
)
from app.users.service import UserService
from app.users.dependencies import get_user_service
from app.auth.dependencies import require_roles

router = APIRouter(
    prefix="/users",
    tags = ['Users']
)



@router.post("/", response_model=UserResponse,  status_code=status.HTTP_201_CREATED , dependencies=[Depends(require_roles('ADMIN'))])
def create_user(user_data : UserCreate, service : UserService = Depends(get_user_service)):
    
    return service.create_user(user_data)
    
    

@router.get('/', response_model = UserPage , dependencies=[Depends(require_roles('ADMIN'))])
def get_users(
    skip: int = Query(default=0, ge=0),
    limit : int  = Query(default=10, gt=1, le=100),
    search : str | None = None ,
    service : UserService = Depends(get_user_service)
):
    users, total = service.get_users(
        skip = skip,
        limit=limit,
        search=search
    )
    
    return UserPage(
        total = total,
        skip = skip,
        limit = limit,
        data = users
    )
    
    
@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int , service: UserService = Depends(get_user_service)):
    return service.get_user_by_id(user_id)





    
    
    
# - APIRouter: groups endpoints belonging to the same feature.
# - prefix="/users": all routes start with /users.
# - tags=["Users"]: groups endpoints in Swagger.
# - UserCreate: validates the JSON body.
# - status.HTTP_201_CREATED: returns HTTP 201 when a resource is created.
# - users.append(user): temporarily stores the new user.
