from abc import ABC, abstractmethod

from app.transactions.schemas import (
    TransactionCreate,
    TransactionResponse
)


class TransactionService(ABC):

    @abstractmethod
    def create_transfer(
        self,
        data: TransactionCreate,
        user_id: int
    ) -> TransactionResponse:
        pass

    @abstractmethod
    def get_transaction_by_id(
        self,
        transaction_id: int,
        user_id: int
    ) -> TransactionResponse:
        pass

    @abstractmethod
    def get_account_transactions(
        self,
        account_id: int,
        user_id: int
    ) -> list[TransactionResponse]:
        pass