from fastapi import APIRouter, Depends, Query, status

from app.transactions.schemas import (
    DepositCreate,
    WithdrawalCreate,
    TransferCreate,
    TransactionResponse,
    TransactionPage
)

from app.transactions.service import TransactionService
from app.transactions.dependencies import get_transaction_service


router = APIRouter(
    prefix="/transactions",
    tags=["Transactions"]
)


@router.post(
    "/deposit",
    response_model=TransactionResponse,
    status_code=status.HTTP_201_CREATED
)
def deposit(
    data: DepositCreate,
    service: TransactionService = Depends(get_transaction_service)
):
    return service.deposit(data)


@router.post(
    "/withdraw",
    response_model=TransactionResponse,
    status_code=status.HTTP_201_CREATED
)
def withdraw(
    data: WithdrawalCreate,
    service: TransactionService = Depends(get_transaction_service)
):
    return service.withdraw(data)


@router.post(
    "/transfer",
    response_model=TransactionResponse,
    status_code=status.HTTP_201_CREATED
)
def transfer(
    data: TransferCreate,
    service: TransactionService = Depends(get_transaction_service)
):
    return service.transfer(data)


@router.get(
    "/account/{account_id}",
    response_model=TransactionPage
)
def get_account_transactions(
    account_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    service: TransactionService = Depends(get_transaction_service)
):
    transactions, total = service.get_account_transactions(
        account_id,
        skip,
        limit
    )

    return TransactionPage(
        total=total,
        skip=skip,
        limit=limit,
        data=transactions
    )