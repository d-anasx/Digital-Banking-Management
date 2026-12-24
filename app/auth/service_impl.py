from sqlalchemy.orm import Session

from app.auth.service import AuthService
from app.auth.schemas import LoginRequest, TokenResponse
from app.auth.exceptions import (
    InvalidCredentialsException,
    BlockedUserException
)
from app.core.jwt import create_access_token, create_refresh_token
from app.users.service_impl import UserServiceImpl
from app.roles.service_impl import RoleServiceImpl

from app.auth.schemas import RefreshRequest, AccessTokenResponse
from app.auth.exceptions import InvalidTokenException
from app.core.jwt import decode_token
from jwt.exceptions import InvalidTokenError  



class AuthServiceImpl(AuthService):
    def __init__(self, db: Session):
        self.user_service = UserServiceImpl(db)
        self.role_service = RoleServiceImpl(db)
        
        
    def login(self, data: LoginRequest) -> TokenResponse :
        # verify email and password
        user = self.user_service.authenticate_user(
            data.email,
            data.password
        )
        if user is None:
            raise InvalidCredentialsException("Email or password is incorrect") 
        
        #  get the user role
        role = self.role_service.get_role_by_id(user.id_role)
        
        # generate jwt token
        access_token = create_access_token(user.id , role.nom)
        
        refresh_token = create_refresh_token(user.id)
        
        # return both tokens
        return TokenResponse(
            access_token = access_token ,
            refresh_token = refresh_token
        )
        
    def refresh_access_token(self, data : RefreshRequest) -> AccessTokenResponse:
        # decode and validate the token
        try : 
            payload = decode_token(data.refresh_token)
        except InvalidTokenException:
            raise InvalidTokenException("Invalid or expired token")
        
        # check that this is a refresh token
        if payload.get('type') != "refresh":
            raise InvalidTokenException("A Refresh Token is required")
        
        # get user id
        user_id = payload.get("sub")
        if user_id is None :
            raise InvalidTokenException("Invalid token payload")
        
        # find the user 
        user = self.user_service.get_user_by_id(int(user_id))
        
        if user is None :
            raise InvalidTokenException("User not found")
        
        # check if the user is blocked
        if user.status == "BLOQUE":
            raise BlockedUserException("Your account is blocked")   
        
        # get the user role
        
        role = self.role_service.get_role_by_id(user.id_role)
        
        # generate a new access token
        
        access_token = create_access_token(
            user.id , role.nom
        )
        
        return AccessTokenResponse(
            access_token= access_token
        )