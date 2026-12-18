import enum
from decimal import Decimal
from datetime import datetime

from sqlalchemy import (
    String,
    ForeignKey,
    Enum,
    Numeric,
    DateTime,
    func
)
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class TransactionType(str, enum.Enum):
    DEPOT = "DEPOT"
    RETRAIT = "RETRAIT"
    VIREMENT = "VIREMENT"


class Transaction(Base):
    __tablename__ = "transactions"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    type: Mapped[TransactionType] = mapped_column(
        Enum(TransactionType, name="transaction_type"),
        nullable=False
    )

    montant: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False
    )

    date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    motif: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    idcompte_source: Mapped[int | None] = mapped_column(
        ForeignKey("accounts.id"),
        nullable=True
    )

    idcompte_destination: Mapped[int | None] = mapped_column(
        ForeignKey("accounts.id"),
        nullable=True
    )