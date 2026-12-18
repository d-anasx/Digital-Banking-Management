from abc import ABC, abstractmethod

from app.assignments.schemas import (
    AffectationCreate,
    AffectationResponse
)


class AffectationService(ABC):
    
    @abstractmethod
    def create_affectation(self, affectation_data: AffectationCreate) -> AffectationResponse:
        pass
    
    
    @abstractmethod
    def get_affectation_by_client(self, client_id: int) -> AffectationResponse:
            pass
        
    
    @abstractmethod
    def get_affectations(self) -> list[AffectationResponse]:
            pass
        
    
    @abstractmethod
    def reassign_client(
        self,
        client_id: int,
        new_manager_id: int
    ) -> AffectationResponse:
        pass
    