from sqlalchemy.orm import Session

from app.transactions.service import TransactionService
from app.transactions.repository import TransactionRepository
from app.transactions.models import Transaction
from app.transactions.schemas import TransactionCreate, TransactionResponse
from app.transactions.mapper import transaction_to_response

from app.transactions.exceptions import (
    TransactionNotFoundException,
    InvalidTransactionException,
    InsufficientBalanceException
)

from app.accounts.service_impl import AccountServiceImpl


class TransactionServiceImpl(TransactionService):

    def __init__(self, db: Session):
        self.db = db
        self.repository = TransactionRepository(db)
        self.account_service = AccountServiceImpl(db)

    def create_transfer(
        self,
        data: TransactionCreate,
        user_id: int
    ) -> TransactionResponse:

        if data.id_compte_source == data.id_compte_destination:
            raise InvalidTransactionException(
                "Source and destination accounts must be different"
            )

        try:
            with self.db.begin():

                source = self.account_service.get_account_by_id(
                    data.id_compte_source
                )

                destination = self.account_service.get_account_by_id(
                    data.id_compte_destination
                )

                # Verify that both accounts belong to this client.
                if (
                    source.id_user != user_id
                    or destination.id_user != user_id
                ):
                    raise InvalidTransactionException(
                        "Both accounts must belong to you"
                    )

                if source.statut != "ACTIF" or destination.statut != "ACTIF":
                    raise InvalidTransactionException(
                        "Both accounts must be active"
                    )

                if source.solde < data.montant:
                    raise InsufficientBalanceException(
                        "Insufficient balance"
                    )

                self.account_service.change_balance(
                    source.id,
                    source.solde - data.montant
                )

                self.account_service.change_balance(
                    destination.id,
                    destination.solde + data.montant
                )

                transaction = Transaction(
                    montant=data.montant,
                    motif=data.motif,
                    id_compte_source=data.id_compte_source,
                    id_compte_destination=data.id_compte_destination
                )

                transaction = self.repository.create(transaction)

            return transaction_to_response(transaction)

        except Exception:
            raise

    def get_transaction_by_id(
        self,
        transaction_id: int,
        user_id: int
    ) -> TransactionResponse:

        transaction = self.repository.get_by_id(transaction_id)

        if transaction is None:
            raise TransactionNotFoundException(
                "Transaction not found"
            )

        if (
            transaction.compte_source.id_user != user_id
            or transaction.compte_destination.id_user != user_id
        ):
            raise InvalidTransactionException(
                "You cannot access this transaction"
            )

        return transaction_to_response(transaction)

    def get_account_transactions(
        self,
        account_id: int,
        user_id: int
    ) -> list[TransactionResponse]:

        account = self.account_service.get_account_by_id(account_id)

        if account.id_user != user_id:
            raise InvalidTransactionException(
                "You cannot access this account's transactions"
            )

        transactions = self.repository.get_by_account_id(account_id)

        return [
            transaction_to_response(transaction)
            for transaction in transactions
        ]