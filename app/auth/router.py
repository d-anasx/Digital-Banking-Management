from fastapi import APIRouter, Depends

from app.auth.schemas import (
    LoginRequest,
    TokenResponse,
    RefreshRequest,
    AccessTokenResponse
)
from app.auth.service import AuthService
from app.auth.dependencies import get_auth_service


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/login", response_model=TokenResponse)
def login(
    data: LoginRequest,
    auth_service: AuthService = Depends(get_auth_service)
):
    return auth_service.login(data)


@router.post("/refresh", response_model=AccessTokenResponse)
def refresh_access_token(
    data: RefreshRequest,
    auth_service: AuthService = Depends(get_auth_service)
):
    return auth_service.refresh_access_token(data)