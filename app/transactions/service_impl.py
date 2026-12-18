from datetime import datetime, time, timedelta, timezone
from decimal import Decimal

from sqlalchemy.orm import Session

from app.transactions.service import TransactionService
from app.transactions.repository import TransactionRepository
from app.transactions.models import Transaction, TransactionType
from app.transactions.schemas import (
    DepositCreate,
    WithdrawalCreate,
    TransferCreate,
    TransactionResponse
)
from app.transactions.mapper import transaction_to_response

from app.transactions.exceptions import (
    InvalidTransactionException,
    InsufficientBalanceException,
    WithdrawalLimitExceededException
)

from app.accounts.service import AccountService
from app.accounts.models import AccountType, AccountStatus

from app.users.service import UserService


class TransactionServiceImpl(TransactionService):

    def __init__(
        self,
        db: Session,
        account_service: AccountService,
        user_service: UserService
    ):
        self.db = db
        self.repository = TransactionRepository(db)
        self.account_service = account_service
        self.user_service = user_service

    def validate_account(self, account):

        if account.statut != AccountStatus.ACTIF:
            raise InvalidTransactionException(
                "This account is blocked"
            )

        user = self.user_service.get_user_by_id(account.iduser)

        if user.statut.value != "ACTIF":
            raise InvalidTransactionException(
                "The account owner is blocked"
            )

    def deposit(self, data: DepositCreate) -> TransactionResponse:

        try:
            account = self.account_service.get_account_for_update(
                data.idcompte
            )

            self.validate_account(account)

            self.account_service.update_balance(
                account.id,
                account.solde + data.montant
            )

            transaction = Transaction(
                type=TransactionType.DEPOT,
                montant=data.montant,
                motif=data.motif,
                idcompte_source=None,
                idcompte_destination=account.id
            )

            created = self.repository.create(transaction)

            self.db.commit()

            return transaction_to_response(created)

        except Exception:
            self.db.rollback()
            raise

    def withdraw(
        self,
        data: WithdrawalCreate
    ) -> TransactionResponse:

        try:
            account = self.account_service.get_account_for_update(
                data.idcompte
            )

            self.validate_account(account)

            if account.typecompte == AccountType.COURANT:
                max_operation = Decimal("2000.00")
                max_daily = Decimal("5000.00")

            else:
                max_operation = Decimal("500.00")
                max_daily = Decimal("1000.00")

            if data.montant > max_operation:
                raise WithdrawalLimitExceededException(
                    f"Maximum withdrawal per operation is {max_operation} MAD"
                )

            if account.solde < data.montant:
                raise InsufficientBalanceException(
                    "Insufficient account balance"
                )

            now = datetime.now(timezone.utc)
            start_date = datetime.combine(
                now.date(), time.min, tzinfo=timezone.utc
            )
            end_date = start_date + timedelta(days=1)

            daily_total = self.repository.get_daily_withdrawals(
                account.id,
                start_date,
                end_date
            )

            if daily_total + data.montant > max_daily:
                raise WithdrawalLimitExceededException(
                    f"Daily withdrawal limit is {max_daily} MAD"
                )

            self.account_service.update_balance(
                account.id,
                account.solde - data.montant
            )

            transaction = Transaction(
                type=TransactionType.RETRAIT,
                montant=data.montant,
                motif=data.motif,
                idcompte_source=account.id,
                idcompte_destination=None
            )

            created = self.repository.create(transaction)

            self.db.commit()

            return transaction_to_response(created)

        except Exception:
            self.db.rollback()
            raise

    def transfer(self, data: TransferCreate) -> TransactionResponse:

        if data.idcompte_source == data.idcompte_destination:
            raise InvalidTransactionException(
                "Source and destination accounts must be different"
            )

        try:
            # Lock accounts in ID order to reduce deadlock risk.
            account_ids = sorted([
                data.idcompte_source,
                data.idcompte_destination
            ])

            accounts = {}

            for account_id in account_ids:
                accounts[account_id] = (
                    self.account_service.get_account_for_update(account_id)
                )

            source = accounts[data.idcompte_source]
            destination = accounts[data.idcompte_destination]

            self.validate_account(source)
            self.validate_account(destination)

            if source.iduser != destination.iduser:
                raise InvalidTransactionException(
                    "Transfers are only allowed between accounts of the same client"
                )

            if source.solde < data.montant:
                raise InsufficientBalanceException(
                    "Insufficient account balance"
                )

            self.account_service.update_balance(
                source.id,
                source.solde - data.montant
            )

            self.account_service.update_balance(
                destination.id,
                destination.solde + data.montant
            )

            transaction = Transaction(
                type=TransactionType.VIREMENT,
                montant=data.montant,
                motif=data.motif,
                idcompte_source=source.id,
                idcompte_destination=destination.id
            )

            created = self.repository.create(transaction)

            self.db.commit()

            return transaction_to_response(created)

        except Exception:
            self.db.rollback()
            raise

    def get_account_transactions(
        self,
        account_id: int,
        skip: int = 0,
        limit: int = 10
    ) -> tuple[list[TransactionResponse], int]:

        self.account_service.get_account_by_id(account_id)

        transactions, total = self.repository.get_by_account(
            account_id,
            skip,
            limit
        )

        return [
            transaction_to_response(item)
            for item in transactions
        ], total