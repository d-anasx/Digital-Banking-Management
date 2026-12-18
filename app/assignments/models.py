from datetime import datetime

from sqlalchemy import ForeignKey, DateTime, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Affectation(Base) :
    __tablename__ = 'affectations'
    __table_args__ = (
        UniqueConstraint('idclient', name='uq_affectation_client'),
    )
    
    id : Mapped[int] = mapped_column(primary_key=True, index=True)
    idclient : Mapped[int] = mapped_column(
        ForeignKey('users.id'),
        nullable=False
    )
    idgestionnaire : Mapped[int] = mapped_column(
        ForeignKey('users.id'),
        nullable=False
    )
    date_affectation: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)