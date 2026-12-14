from fastapi import APIRouter, status
from app.users.schemas import UserCreate

router = APIRouter(
    prefix="/users",
    tags = ['Users']
)

# temp storage
users = []

@router.get('/')
def get_users():
    return users

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_user(user : UserCreate):
    users.append(user)
    return {
        "message": "user created",
        "user": user
    }
    
    
    
    
# - APIRouter: groups endpoints belonging to the same feature.
# - prefix="/users": all routes start with /users.
# - tags=["Users"]: groups endpoints in Swagger.
# - UserCreate: validates the JSON body.
# - status.HTTP_201_CREATED: returns HTTP 201 when a resource is created.
# - users.append(user): temporarily stores the new user.
