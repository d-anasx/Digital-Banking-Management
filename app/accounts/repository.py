from sqlalchemy import select, func, or_
from sqlalchemy.orm import Session

from app.accounts.models import Account


class AccountRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, account: Account) -> Account:
        self.db.add(account)
        self.db.flush()
        self.db.refresh(account)
        return account

    def get_by_id(self, account_id: int) -> Account | None:
        statement = select(Account).where(Account.id == account_id)
        return self.db.scalar(statement)

    def get_by_number(self, account_number: str) -> Account | None:
        statement = select(Account).where(
            Account.numerocompte == account_number
        )
        return self.db.scalar(statement)

    def get_by_user_and_type(
        self,
        user_id: int,
        account_type
    ) -> Account | None:
        statement = select(Account).where(
            Account.iduser == user_id,
            Account.typecompte == account_type
        )
        return self.db.scalar(statement)

    def get_all(
        self,
        skip: int = 0,
        limit: int = 10,
        search: str | None = None
    ) -> tuple[list[Account], int]:

        statement = select(Account)

        if search:
            statement = statement.where(
                or_(
                    Account.numerocompte.ilike(f"%{search}%")
                )
            )

        count_statement = select(func.count()).select_from(
            statement.subquery()
        )

        total = self.db.scalar(count_statement) or 0

        statement = (
            statement
            .order_by(Account.id)
            .offset(skip)
            .limit(limit)
        )

        accounts = list(self.db.scalars(statement).all())

        return accounts, total

    def get_by_user(self, user_id: int) -> list[Account]:
        statement = (
            select(Account)
            .where(Account.iduser == user_id)
            .order_by(Account.id)
        )

        return list(self.db.scalars(statement).all())
    
    def get_by_id_for_update(self, account_id: int) -> Account | None:
        statement = (
            select(Account)
            .where(Account.id == account_id)
            .with_for_update()
    )
        return self.db.scalar(statement)


    def update_balance(self, account: Account, new_balance) -> Account:
        account.solde = new_balance
        self.db.flush()
        self.db.refresh(account)
        return account