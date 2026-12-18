from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.transactions.models import TransactionType


class DepositCreate(BaseModel):
    idcompte: int = Field(gt=0)
    montant: Decimal = Field(gt=0, max_digits=15, decimal_places=2)
    motif: str | None = None


class WithdrawalCreate(BaseModel):
    idcompte: int = Field(gt=0)
    montant: Decimal = Field(gt=0, max_digits=15, decimal_places=2)
    motif: str | None = None


class TransferCreate(BaseModel):
    idcompte_source: int = Field(gt=0)
    idcompte_destination: int = Field(gt=0)
    montant: Decimal = Field(gt=0, max_digits=15, decimal_places=2)
    motif: str | None = None


class TransactionResponse(BaseModel):
    id: int
    type: TransactionType
    montant: Decimal
    date: datetime
    motif: str | None
    idcompte_source: int | None
    idcompte_destination: int | None

    model_config = ConfigDict(from_attributes=True)


class TransactionPage(BaseModel):
    total: int
    skip: int
    limit: int
    data: list[TransactionResponse]