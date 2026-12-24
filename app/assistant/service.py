from abc import ABC, abstractmethod

from app.assistant.schemas import AssistantRequest, AssistantResponse

class AssistantService(ABC):
    @abstractmethod
    def ask(self, data: AssistantRequest) -> AssistantResponse :
        pass