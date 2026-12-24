from datetime import datetime, timezone
from decimal import Decimal

from sqlalchemy import Numeric, String, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Transaction(Base):
    __tablename__ = "transactions"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    montant: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False
    )

    date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    motif: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    id_compte_source: Mapped[int] = mapped_column(
        ForeignKey("accounts.id"),
        nullable=False
    )

    id_compte_destination: Mapped[int] = mapped_column(
        ForeignKey("accounts.id"),
        nullable=False
    )

    compte_source = relationship(
        "Account",
        foreign_keys=[id_compte_source]
    )

    compte_destination = relationship(
        "Account",
        foreign_keys=[id_compte_destination]
    )