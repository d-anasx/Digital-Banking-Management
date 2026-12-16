from app.core.exceptions import DBMSException

class UserNotFoundException(DBMSException):
    pass

class UserAlreadyExistsException(DBMSException):
    pass