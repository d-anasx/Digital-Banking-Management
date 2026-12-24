from pydantic import BaseModel, EmailStr, ConfigDict, Field

from app.users.models import UserStatus

# Pydantic schema: validates data entering or leaving your API.


class UserCreate(BaseModel):
    nom : str = Field(min_length=2 , max_length=100)
    prenom : str = Field(min_length=2 , max_length=100)
    email : EmailStr
    password : str = Field(min_length=8)
    id_role : int = Field(gt=0)
    

class UserResponse(BaseModel):
    id : int
    nom: str
    prenom: str
    email : EmailStr
    status : UserStatus
    id_role : int 
    
    model_config = ConfigDict(from_attributes=True) # This allows Pydantic to build the response from a SQLAlchemy object, reading its attributes directly.
    
    
class UserPage(BaseModel):
    total: int
    skip: int
    limit: int
    data: list[UserResponse]
