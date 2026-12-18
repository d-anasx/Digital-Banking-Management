from sqlalchemy import select
from sqlalchemy.orm import Session

from app.assignments.models import Affectation

class AffectationRepository :
    def __init__(self , db : Session):
        self.db = db
        
    def create(self, affectation: Affectation) -> Affectation :
        self.db.add(affectation)
        self.db.flush()
        self.db.refresh(affectation)
        return affectation

    def get_by_client_id(self, client_id : int) -> Affectation | None:
        stmt = select(Affectation).where(
            Affectation.idclient == client_id
        )
        
        return self.db.scalar(stmt)
    
    def get_by_id(self, id : int) -> Affectation | None:
            stmt = select(Affectation).where(
                Affectation.id == id
            )
            
            return self.db.scalar(stmt)
        
    
    def get_all(self) -> list[Affectation]:
        stmt = select(Affectation).order_by(Affectation.id)
        return list(self.db.scalars(stmt).all())
    
    def update(self, affectation: Affectation) -> Affectation:
        self.db.flush()
        self.db.refresh(affectation)
        return affectation