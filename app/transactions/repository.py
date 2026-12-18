from datetime import datetime

from sqlalchemy import select, func, or_
from sqlalchemy.orm import Session

from app.transactions.models import Transaction, TransactionType


class TransactionRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, transaction: Transaction) -> Transaction:
        self.db.add(transaction)
        self.db.flush()
        self.db.refresh(transaction)
        return transaction

    def get_by_id(self, transaction_id: int) -> Transaction | None:
        statement = select(Transaction).where(
            Transaction.id == transaction_id
        )
        return self.db.scalar(statement)

    def get_by_account(
        self,
        account_id: int,
        skip: int = 0,
        limit: int = 10
    ) -> tuple[list[Transaction], int]:

        statement = select(Transaction).where(
            or_(
                Transaction.idcompte_source == account_id,
                Transaction.idcompte_destination == account_id
            )
        )

        count_statement = select(func.count()).select_from(
            statement.subquery()
        )

        total = self.db.scalar(count_statement) or 0

        statement = (
            statement
            .order_by(Transaction.date.desc(), Transaction.id.desc())
            .offset(skip)
            .limit(limit)
        )

        transactions = list(self.db.scalars(statement).all())

        return transactions, total

    def get_daily_withdrawals(
        self,
        account_id: int,
        start_date: datetime,
        end_date: datetime
    ) -> float:

        statement = select(
            func.coalesce(func.sum(Transaction.montant), 0)
        ).where(
            Transaction.type == TransactionType.RETRAIT,
            Transaction.idcompte_source == account_id,
            Transaction.date >= start_date,
            Transaction.date < end_date
        )

        return self.db.scalar(statement) or 0