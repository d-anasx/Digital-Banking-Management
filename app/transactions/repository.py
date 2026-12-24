from sqlalchemy.orm import Session

from app.transactions.models import Transaction


class TransactionRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, transaction: Transaction) -> Transaction:
        self.db.add(transaction)
        self.db.flush()
        self.db.refresh(transaction)
        return transaction

    def get_by_id(self, transaction_id: int) -> Transaction | None:
        return (
            self.db.query(Transaction)
            .filter(Transaction.id == transaction_id)
            .first()
        )

    def get_by_account_id(self, account_id: int) -> list[Transaction]:
        return (
            self.db.query(Transaction)
            .filter(
                (Transaction.id_compte_source == account_id)
                | (Transaction.id_compte_destination == account_id)
            )
            .order_by(Transaction.date.desc())
            .all()
        )