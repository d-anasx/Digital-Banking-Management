from app.core.exceptions import DBMSException


class AffectationNotFoundException(DBMSException):
    pass


class AffectationAlreadyExistsException(DBMSException):
    pass


class InvalidAssignmentException(DBMSException):
    pass
    '''The assignment is invalid, for example, the user is not a CLIENT or GESTIONNAIRE, or one of them is blocked.'''