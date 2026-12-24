from fastapi import APIRouter, Depends, Query, status

from app.accounts.schemas import (
    AccountCreate,
    AccountResponse,
    AccountPage
)

from app.accounts.service import AccountService
from app.accounts.dependencies import get_account_service
from app.auth.dependencies import require_roles


router = APIRouter(
    prefix="/accounts",
    tags=["Accounts"]
)


# Create an account
@router.post(
    "/",
    response_model=AccountResponse,
    status_code=status.HTTP_201_CREATED, dependencies=[Depends(require_roles('GESTIONNAIRE'))]
)
def create_account(
    account_data: AccountCreate,
    service: AccountService = Depends(get_account_service)
):
    return service.create_account(account_data)


# Get all accounts with pagination and search
@router.get(
    "/",
    response_model=AccountPage, dependencies=[Depends(require_roles("ADMIN"))]
)
def get_accounts(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    search: str | None = None,
    service: AccountService = Depends(get_account_service)
):
    accounts, total = service.get_accounts(
        skip=skip,
        limit=limit,
        search=search
    )

    return AccountPage(
        total=total,
        skip=skip,
        limit=limit,
        data=accounts
    )


# Get an account by ID
@router.get(
    "/{account_id}",
    response_model=AccountResponse
)
def get_account_by_id(
    account_id: int,
    service: AccountService = Depends(get_account_service)
):
    return service.get_account_by_id(account_id)


# Get all accounts belonging to a client
@router.get(
    "/user/{user_id}",
    response_model=list[AccountResponse]
)
def get_accounts_by_user(
    user_id: int,
    service: AccountService = Depends(get_account_service)
):
    return service.get_accounts_by_user(user_id)