import enum
from sqlalchemy import String, ForeignKey, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.roles.models import Role


class UserStatus(str, enum.Enum):
    ACTIF = "ACTIF"
    BLOQUE = "BLOQUE"
    
class User(Base) :
    __tablename__  = "users"
    
    id : Mapped[int] = mapped_column(primary_key=True , index=True)
    nom : Mapped[str] = mapped_column(String(100), nullable=False)
    prenom : Mapped[str] = mapped_column(String(100), nullable=False)
    
    email : Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False
    )
    
    password_hash : Mapped[str | None ] = mapped_column(String(255), nullable=True)
    
    status : Mapped[UserStatus]  = mapped_column(
        Enum(UserStatus, name = "user_status"),
        default=UserStatus.ACTIF,
        nullable=False
    )
    
    id_role : Mapped[int] = mapped_column(
        ForeignKey("roles.id"),
        nullable=False
    )
    
    role : Mapped[Role]  = relationship()
    