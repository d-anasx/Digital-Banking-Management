from app.core.exceptions import DBMSException


class AssistantException(DBMSException):
    pass


class GeminiAPIException(AssistantException):
    pass