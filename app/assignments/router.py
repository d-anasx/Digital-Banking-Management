from fastapi import APIRouter, Depends, status

from app.assignments.schemas import (
    AffectationCreate,
    AffectationResponse
)

from app.assignments.service import AffectationService
from app.assignments.dependencies import get_affectation_service
from app.auth.dependencies import require_roles

router = APIRouter(
    prefix="/assignments",
    tags = ["assignments"]
)

@router.post('/', response_model=AffectationResponse, status_code=status.HTTP_201_CREATED , dependencies=[Depends(require_roles("ADMIN"))])
def create_affectation(affectation_data: AffectationCreate, service : AffectationService = Depends(get_affectation_service)):
    return service.create_affectation(affectation_data)


@router.get("/", response_model=list[AffectationResponse])
def get_affectations( service: AffectationService = Depends(get_affectation_service)):
    return service.get_affectations()


@router.get(
    "/client/{client_id}",
    response_model=AffectationResponse
)
def get_affectation_by_client(
    client_id: int,
    service: AffectationService = Depends(get_affectation_service)
):
    return service.get_affectation_by_client(client_id)


@router.put(
    "/client/{client_id}/manager/{new_manager_id}",
    response_model=AffectationResponse
)
def reassign_client(
    client_id: int,
    new_manager_id: int,
    service: AffectationService = Depends(get_affectation_service)
):
    return service.reassign_client(client_id, new_manager_id)
