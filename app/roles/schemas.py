from typing import Literal

from pydantic import BaseModel, ConfigDict

class RoleCreate(BaseModel):
    nom : Literal["CLIENT", "GESTIONNAIRE", "ADMIN"]
    
class RoleResponse(BaseModel):
    id: int 
    nom: str
    
    model_config = ConfigDict(from_attributes=True)