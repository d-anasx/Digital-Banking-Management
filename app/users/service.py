from abc import ABC, abstractmethod

from app.users.schemas import UserCreate, UserResponse

class UserService(ABC):
    @abstractmethod
    def create_user(self, user_data: UserCreate) -> UserResponse:
        pass    
    
    @abstractmethod
    def get_user_by_id(self, user_id: int ) -> UserResponse:
        pass
    
    @abstractmethod
    def get_users(
        self,
        skip: int = 0,
        limit: int = 10,
        search: str | None = None
    ) -> tuple[list[UserResponse], int]:
        pass
    
    @abstractmethod
    def authenticate_user(
        self,
        email: str,
        password: str
    ) -> UserResponse | None:
        pass