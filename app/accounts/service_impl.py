import secrets
from decimal import Decimal

from sqlalchemy.orm import Session

from app.accounts.service import AccountService
from app.accounts.repository import AccountRepository
from app.accounts.models import Account, AccountType, AccountStatus
from app.accounts.schemas import AccountCreate, AccountResponse
from app.accounts.mapper import account_to_response

from app.accounts.exceptions import (
    AccountNotFoundException,
    AccountAlreadyExistsException,
    InvalidAccountException
)

from app.users.service import UserService
from app.roles.service import RoleService


class AccountServiceImpl(AccountService):

    def __init__(
        self,
        db: Session,
        user_service: UserService,
        role_service: RoleService
    ):
        self.db = db
        self.repository = AccountRepository(db)
        self.user_service = user_service
        self.role_service = role_service

    def validate_client(self, user_id: int):

        client = self.user_service.get_user_by_id(user_id)

        role = self.role_service.get_role_by_id(client.id_role)

        if role.nom != "CLIENT":
            raise InvalidAccountException(
                "Only clients can own bank accounts"
            )

        if client.statut.value != "ACTIF":
            raise InvalidAccountException(
                "A blocked client cannot create an account"
            )

        return client

    def generate_account_number(self) -> str:

        while True:
            number = f"FB{secrets.randbelow(10**12):012d}"

            existing = self.repository.get_by_number(number)

            if existing is None:
                return number

    def create_account(
        self,
        account_data: AccountCreate
    ) -> AccountResponse:

        self.validate_client(account_data.iduser)

        existing = self.repository.get_by_user_and_type(
            account_data.iduser,
            account_data.typecompte
        )

        if existing:
            raise AccountAlreadyExistsException(
                "The client already has an account of this type"
            )

        try:
            account = Account(
                numerocompte=self.generate_account_number(),
                solde=Decimal("0.00"),
                typecompte=account_data.typecompte,
                statut=AccountStatus.ACTIF,
                iduser=account_data.iduser
            )

            created = self.repository.create(account)

            self.db.commit()

            return account_to_response(created)

        except Exception:
            self.db.rollback()
            raise

    def get_account_by_id(
        self,
        account_id: int
    ) -> AccountResponse:

        account = self.repository.get_by_id(account_id)

        if account is None:
            raise AccountNotFoundException(
                f"Account with ID {account_id} was not found"
            )

        return account_to_response(account)

    def get_accounts(
        self,
        skip: int = 0,
        limit: int = 10,
        search: str | None = None
    ) -> tuple[list[AccountResponse], int]:

        accounts, total = self.repository.get_all(
            skip=skip,
            limit=limit,
            search=search
        )

        return [
            account_to_response(account)
            for account in accounts
        ], total

    def get_accounts_by_user(
        self,
        user_id: int
    ) -> list[AccountResponse]:

        self.validate_client(user_id)

        accounts = self.repository.get_by_user(user_id)

        return [
            account_to_response(account)
            for account in accounts
        ]
        
    def get_account_for_update(self, account_id: int) -> AccountResponse:
        account = self.repository.get_by_id_for_update(account_id)

        if account is None:
            raise AccountNotFoundException(
                f"Account with ID {account_id} was not found"
            )

        return account_to_response(account)


    def update_balance(
        self,
        account_id: int,
        new_balance: Decimal
    ) -> AccountResponse:
    
        account = self.repository.get_by_id_for_update(account_id)
    
        if account is None:
            raise AccountNotFoundException(
                f"Account with ID {account_id} was not found"
            )
    
        updated = self.repository.update_balance(account, new_balance)
    
        return account_to_response(updated)