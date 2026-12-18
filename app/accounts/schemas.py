from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.accounts.models import AccountType, AccountStatus


class AccountCreate(BaseModel):
    iduser: int = Field(gt=0)
    typecompte: AccountType


class AccountResponse(BaseModel):
    id: int
    numerocompte: str
    solde: Decimal
    typecompte: AccountType
    statut: AccountStatus
    dateouverture: datetime
    iduser: int

    model_config = ConfigDict(from_attributes=True)


class AccountPage(BaseModel):
    total: int
    skip: int
    limit: int
    data: list[AccountResponse]