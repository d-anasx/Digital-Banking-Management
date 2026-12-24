from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, Field, ConfigDict


class TransactionCreate(BaseModel):
    montant: Decimal = Field(gt=0, decimal_places=2)
    motif: str | None = Field(default=None, max_length=255)
    id_compte_source: int
    id_compte_destination: int


class TransactionResponse(BaseModel):
    id: int
    montant: Decimal
    date: datetime
    motif: str | None
    id_compte_source: int
    id_compte_destination: int

    model_config = ConfigDict(from_attributes=True)