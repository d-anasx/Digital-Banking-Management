from app.assignments.models import Affectation
from app.assignments.schemas import AffectationResponse

def affectation_to_response(affectation : Affectation) -> AffectationResponse:
    return AffectationResponse(id=affectation.id,
                            idclient=affectation.idclient,
                            idgestionnaire= affectation.idgestionnaire,
                            date_affectation= affectation.date_affectation
                            )
    
    