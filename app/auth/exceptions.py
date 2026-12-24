from app.core.exceptions import DBMSException


class InvalidCredentialsException(DBMSException):
    """email or password is incorrect"""


class InvalidTokenException(DBMSException):
    """JWT token is invalid or expired """


class BlockedUserException(DBMSException):
    """blocked user tries to authenticate"""


class InsufficientPermissionsException(DBMSException):
    """a user does not have permission"""