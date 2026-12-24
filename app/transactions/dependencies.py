from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.transactions.service import TransactionService
from app.transactions.service_impl import TransactionServiceImpl


def get_transaction_service(
    db: Session = Depends(get_db)
) -> TransactionService:

    return TransactionServiceImpl(db)