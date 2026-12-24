from app.assistant.service import AssistantService
from app.assistant.service_impl import AssistantServiceImpl


def get_assistant_service() -> AssistantService:
    return AssistantServiceImpl()