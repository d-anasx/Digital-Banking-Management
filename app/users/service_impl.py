
from sqlalchemy.orm import Session

from app.users.service import UserService
from app.users.repository import UserRepository
from app.users.schemas import UserCreate, UserResponse
from app.users.mapper import (
    user_create_to_model,
    user_to_response
)
from app.users.exceptions import (
    UserNotFoundException,
    UserAlreadyExistsException
)
from app.core.security import hash_password
from app.core.security import verify_password

class UserServiceImpl(UserService):

    def __init__(self, db: Session):
        self.db = db
        self.repository = UserRepository(db)

    def create_user(self, user_data: UserCreate) -> UserResponse:

        # Check if the email is already used
        existing_user = self.repository.get_by_email(user_data.email)

        if existing_user:
            raise UserAlreadyExistsException(
                "A user with this email already exists"
            )

        try:
            hashed_password = hash_password(user_data.password)
            # Convert Pydantic schema into SQLAlchemy model
            user_model = user_create_to_model(user_data, hashed_password)

            # Save the user through the repository
            created_user = self.repository.create(user_model)

            # Convert the saved model into a response schema
            response = user_to_response(created_user)

            # Confirm the database transaction
            self.db.commit()

            return response

        except Exception:
            self.db.rollback()
            raise

    def get_user_by_id(self, user_id: int) -> UserResponse:

        user = self.repository.get_by_id(user_id)

        if user is None:
            raise UserNotFoundException(
                f"User with ID {user_id} was not found"
            )   

        return user_to_response(user)

    def get_users(
        self,
        skip: int = 0,
        limit: int = 10,
        search: str | None = None
    ) -> tuple[list[UserResponse], int]:

        users, total = self.repository.get_all(
            skip=skip,
            limit=limit,
            search=search
        )

        responses = [
            user_to_response(user)
            for user in users
        ]

        return responses, total
    
    def authenticate_user(self, email, password) -> UserResponse | None :
        user = self.repository.get_by_email(email)
        
        if user is None : 
            return None
        
        if user.password_hash is None :
            return None
        
        if not verify_password(password, user.password_hash) :
            return None
        
        return user_to_response(user)
        
