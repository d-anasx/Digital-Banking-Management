from abc import ABC, abstractmethod
from decimal import Decimal

from app.transactions.schemas import (
    DepositCreate,
    WithdrawalCreate,
    TransferCreate,
    TransactionResponse
)


class TransactionService(ABC):

    @abstractmethod
    def deposit(self, data: DepositCreate) -> TransactionResponse:
        pass

    @abstractmethod
    def withdraw(self, data: WithdrawalCreate) -> TransactionResponse:
        pass

    @abstractmethod
    def transfer(self, data: TransferCreate) -> TransactionResponse:
        pass

    @abstractmethod
    def get_account_transactions(
        self,
        account_id: int,
        skip: int = 0,
        limit: int = 10
    ) -> tuple[list[TransactionResponse], int]:
        pass