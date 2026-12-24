import logging

from google import genai
from google.genai import types
from google.genai.errors import APIError

from app.core.config import settings
from app.assistant.service import AssistantService
from app.assistant.schemas import AssistantRequest, AssistantResponse
from app.assistant.exceptions import GeminiAPIException

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """
You are FinBank Assistant, a helpful banking assistant for FinBank Solutions.

Your responsibilities:
- Explain banking concepts in simple language.
- Explain current accounts, savings accounts, deposits,
  withdrawals, transfers and banking security.
- Answer questions related to general banking practices.
- Be polite, clear and professional.

Rules:
- Only answer questions related to banking and financial services.
- Do not invent information about FinBank Solutions.
- Never pretend to access customer accounts, balances or transactions.
- Never request passwords, PINs, API keys or authentication tokens.
- If a question is outside your domain, politely explain your limitations.
- Do not provide fabricated account-specific information.
"""

class AssistantServiceImpl(AssistantService) :
    def __init__(self):
        self.client = genai.Client(api_key=settings.GEMINI_API_KEY)
    
    def ask(self, data : AssistantRequest) -> AssistantResponse:
        try :
            response = self.client.models.generate_content(
                model=settings.GEMINI_MODEL,
                contents=data.question,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT,
                    temperature=settings.GEMINI_TEMPERATURE,
                    max_output_tokens=settings.GEMINI_MAX_OUTPUT_TOKENS
                )
            )
            
            answer = response.text 
            if not answer:
                raise GeminiAPIException(
                    "Gemini returned an empty response"
                )
                
            return AssistantResponse(answer= answer)
        
        except Exception as error:
            logger.exception('Unexpected assistant error occurred')
            raise GeminiAPIException(
                "An unexpected error occurred in the banking assistant"
            ) from error
            