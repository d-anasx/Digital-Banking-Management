from pydantic import BaseModel, Field, ConfigDict

class AssistantRequest(BaseModel):
    question: str = Field(min_length=1, max_length=2000)
    model_config = ConfigDict(str_strip_whitespace=True)

class AssistantResponse(BaseModel):
    answer: str