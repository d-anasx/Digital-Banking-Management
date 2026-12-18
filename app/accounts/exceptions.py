from app.core.exceptions import DBMSException


class AccountNotFoundException(DBMSException):
    pass


class AccountAlreadyExistsException(DBMSException):
    pass


class InvalidAccountException(DBMSException):
    pass