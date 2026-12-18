from app.core.exceptions import DBMSException


class TransactionNotFoundException(DBMSException):
    pass


class InvalidTransactionException(DBMSException):
    pass


class InsufficientBalanceException(DBMSException):
    pass


class WithdrawalLimitExceededException(DBMSException):
    pass