from abc import ABC, abstractmethod

from app.auth.schemas import (
    LoginRequest,
    TokenResponse,
    RefreshRequest,
    AccessTokenResponse
)

class AuthService(ABC):

    @abstractmethod
    def login(self, data: LoginRequest) -> TokenResponse:
        pass

    @abstractmethod
    def refresh_access_token( self, data: RefreshRequest) -> AccessTokenResponse:
        pass