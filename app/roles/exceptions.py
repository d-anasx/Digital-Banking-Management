from app.core.exceptions import DBMSException


class RoleNotFoundException(DBMSException):
    pass


class RoleAlreadyExistsException(DBMSException):
    pass