from abc import ABC, abstractmethod
from decimal import Decimal

from app.accounts.schemas import AccountCreate, AccountResponse


class AccountService(ABC):

    @abstractmethod
    def create_account(self, account_data: AccountCreate) -> AccountResponse:
        pass

    @abstractmethod
    def get_account_by_id(self, account_id: int) -> AccountResponse:
        pass

    @abstractmethod
    def get_accounts(
        self,
        skip: int = 0,
        limit: int = 10,
        search: str | None = None
    ) -> tuple[list[AccountResponse], int]:
        pass

    @abstractmethod
    def get_accounts_by_user(self, user_id: int) -> list[AccountResponse]:
        pass
    
    @abstractmethod
    def get_account_for_update(self, account_id: int) -> AccountResponse:
        pass

    @abstractmethod
    def update_balance(self, account_id: int, new_balance: Decimal) -> AccountResponse:
        pass