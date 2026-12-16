from sqlalchemy import select, func, or_
from sqlalchemy.orm import Session

from app.users.models import User

class UserRepository:
    def __int__(self, db: Session):
        self.db = db
    
    
    def create(self, user: User) -> User:
        self.db.add(user)
        self.db.flush()
        self.db.refresh(user)
        return user 
    
    def get_by_id(self, user_id: int) ->  User | None:
        statement = select(User).where(User.id == user_id)
        return self.db.scalar(statement)
    
    def get_by_email(self, email: str) -> User | None :
        stmnt = select(User).where(User.email == email)
        return self.db.scalar(stmnt)

        
    def get_all(self,skip: int = 0, limit: int = 10, search: str | None = None ) -> tuple[list[User], int ]:
        stmnt = select(User)
        
        if search:
            stmnt = stmnt.where(
                or_(
                    User.nom.ilike(f"%{search}%"), # Searches for names containing search , without case sensitivity on PostgreSQL.
                    User.prenom.ilike(f"%{search}%")
                )
            )
            count_statement = select(func.count()).select_from(
                stmnt.subquery()
            )
            total = self.db.scalar(count_statement) or 0
            
            stmnt = (
                stmnt
                .order_by(User.id)
                .offset(skip)
                .limit(limit)
            )
            
            users = list(self.db.scalars(stmnt).all())
            
            return users, total