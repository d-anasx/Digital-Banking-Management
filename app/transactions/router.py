from fastapi import APIRouter, Depends

from app.transactions.schemas import (
    TransactionCreate,
    TransactionResponse
)

from app.transactions.service import TransactionService
from app.transactions.dependencies import get_transaction_service

from app.auth.dependencies import (
    get_current_user,
    require_roles
)

router = APIRouter(
    prefix="/transactions",
    tags=["Transactions"]
)


@router.post(
    "/transfer",
    response_model=TransactionResponse,
    dependencies=[Depends(require_roles("CLIENT"))]
)
def create_transfer(
    data: TransactionCreate,
    current_user=Depends(get_current_user),
    transaction_service: TransactionService = Depends(get_transaction_service)
):
    return transaction_service.create_transfer(
        data,
        current_user.id
    )


@router.get(
    "/{transaction_id}",
    response_model=TransactionResponse,
    dependencies=[Depends(require_roles("CLIENT"))]
)
def get_transaction(
    transaction_id: int,
    current_user=Depends(get_current_user),
    transaction_service: TransactionService = Depends(get_transaction_service)
):
    return transaction_service.get_transaction_by_id(
        transaction_id,
        current_user.id
    )


@router.get(
    "/accounts/{account_id}",
    response_model=list[TransactionResponse],
    dependencies=[Depends(require_roles("CLIENT"))]
)
def get_account_transactions(
    account_id: int,
    current_user=Depends(get_current_user),
    transaction_service: TransactionService = Depends(get_transaction_service)
):
    return transaction_service.get_account_transactions(
        account_id,
        current_user.id
    )