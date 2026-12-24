from fastapi import APIRouter, Depends

from app.assistant.schemas import AssistantRequest, AssistantResponse
from app.assistant.service import AssistantService
from app.assistant.dependencies import get_assistant_service
from app.auth.dependencies import require_roles


router = APIRouter(
    prefix="/assistant",
    tags=["Banking Assistant"]
)

@router.post('/ask', response_model=AssistantResponse)
def ask_assistant(
    data: AssistantRequest,
    service: AssistantService = Depends(get_assistant_service),
    current_user=Depends(
        require_roles("CLIENT", "GESTIONNAIRE", "ADMIN")
    )
):
    return service.ask(data)