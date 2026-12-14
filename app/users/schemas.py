from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    nom : str
    prenom : str
    email : EmailStr