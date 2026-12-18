from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.accounts.service import AccountService
from app.accounts.dependencies import get_account_service

from app.users.service import UserService
from app.users.dependencies import get_user_service

from app.transactions.service import TransactionService
from app.transactions.service_impl import TransactionServiceImpl


def get_transaction_service(
    db: Session = Depends(get_db),
    account_service: AccountService = Depends(get_account_service),
    user_service: UserService = Depends(get_user_service)
) -> TransactionService:

    return TransactionServiceImpl(
        db=db,
        account_service=account_service,
        user_service=user_service
    )