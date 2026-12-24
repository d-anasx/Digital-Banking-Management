from app.users.models import User
from app.users.schemas import UserCreate, UserResponse

def user_create_to_model(user_data: UserCreate, password_hash: str) -> User:
    return User(
        nom = user_data.nom,
        prenom = user_data.prenom,
        email = user_data.email,
        password_hash = password_hash,
        id_role = user_data.id_role
    )
    

def user_to_response(user: User) -> UserResponse:
    return UserResponse(
        id = user.id,
        nom = user.nom,
        prenom = user.prenom,
        email = user.email,
        status = user.status,
        id_role = user.id_role
    )