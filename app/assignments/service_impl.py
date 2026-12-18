from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.assignments.service import AffectationService
from app.assignments.repository import AffectationRepository
from app.assignments.models import Affectation
from app.assignments.schemas import AffectationCreate, AffectationResponse
from app.assignments.mapper import affectation_to_response

from app.users.service import UserService
from app.roles.service import RoleService

from app.assignments.exceptions import (
    AffectationNotFoundException,
    AffectationAlreadyExistsException,
    InvalidAssignmentException
)




class AffectationServiceImpl(AffectationService):
    def __init__(
        self,
        db: Session,
        user_service: UserService,
        role_service: RoleService
    ):
        self.db = db
        self.repository = AffectationRepository(db)
        self.user_service = user_service
        self.role_service = role_service
        
    def validate_users(self, client_id: int, manager_id: int):

        client = self.user_service.get_user_by_id(client_id)
        manager = self.user_service.get_user_by_id(manager_id)
        
        client_role = self.role_service.get_role_by_id(client.id_role)
        manager_role = self.role_service.get_role_by_id(manager.id_role)
        
        if client_role.nom != "CLIENT":
            raise InvalidAssignmentException("The user must have the CLIENT role")
        
        if manager_role.nom != "GESTIONNAIRE":
            raise InvalidAssignmentException("The user must have the GESTIONNAIRE role")
        
        if client.status.value != "ACTIF":
            raise InvalidAssignmentException("The client is blocked")
        
        if manager.status.value != "ACTIF":
            raise InvalidAssignmentException("The manager is blocked")
        
    
    def create_affectation(self, affectation_data: AffectationCreate) -> AffectationResponse :
        self.validate_users(
            affectation_data.idclient,
            affectation_data.idgestionnaire
        )
        
        existing = self.repository.get_by_client_id(
            affectation_data.idclient
        )
        
        if existing:
            raise AffectationAlreadyExistsException("This client already has a manager")
        
        try:
            affectation = Affectation(
                idclient=affectation_data.idclient,
                idgestionnaire=affectation_data.idgestionnaire
            )
            created = self.repository.create(affectation)
            self.db.commit()
            
            return affectation_to_response(created)
        
        except Exception:
            self.db.rollback()
            raise
        
        
    
    def get_affectation_by_client( self, client_id: int) -> AffectationResponse:

        affectation = self.repository.get_by_client_id(client_id)

        if affectation is None:
            raise AffectationNotFoundException("No assignment found for this client")

        return affectation_to_response(affectation)
    

    def get_affectations(self) -> list[AffectationResponse]:

        affectations = self.repository.get_all()

        return [
            affectation_to_response(item)
            for item in affectations
        ]

    def reassign_client( self, client_id: int, new_manager_id: int) -> AffectationResponse:

        self.validate_users(client_id, new_manager_id)

        affectation = self.repository.get_by_client_id(client_id)

        if affectation is None:
            raise AffectationNotFoundException("This client has no existing assignment")

        try:
            affectation.idgestionnaire = new_manager_id
            affectation.date_affectation = datetime.now(timezone.utc)

            updated = self.repository.update(affectation)

            self.db.commit()

            return affectation_to_response(updated)

        except Exception:
            self.db.rollback()
            raise
            
        