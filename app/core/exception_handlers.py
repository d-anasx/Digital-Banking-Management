from fastapi import Request
from fastapi.responses import JSONResponse
import logging
from app.core.exceptions import DBMSException

from app.users.exceptions import (
     UserAlreadyExistsException,
     UserNotFoundException
)

from app.roles.exceptions import (
    RoleNotFoundException,
    RoleAlreadyExistsException
)

from app.assignments.exceptions import (
    AffectationNotFoundException,
    AffectationAlreadyExistsException,
    InvalidAssignmentException
)

from app.accounts.exceptions import (
    AccountNotFoundException,
    AccountAlreadyExistsException,
    InvalidAccountException
)

from app.transactions.exceptions import (
    TransactionNotFoundException,
    InvalidTransactionException,
    InsufficientBalanceException,
    WithdrawalLimitExceededException
)

logger = logging.getLogger(__name__)

async def dbms_exception_handler(
    request: Request,
    exc : DBMSException
):
    if isinstance(exc,(
        UserNotFoundException,
        RoleNotFoundException,
        AffectationNotFoundException,
        AccountNotFoundException
    )) :
        status_code = 404
    
    elif isinstance(exc,(
            UserAlreadyExistsException,
            RoleAlreadyExistsException,
            AffectationAlreadyExistsException,
            AccountAlreadyExistsException
        )) :
        status_code = 409
    
    elif isinstance(exc, (
            InvalidAssignmentException,
            InvalidAccountException,
            InvalidTransactionException,
            InsufficientBalanceException,
            WithdrawalLimitExceededException
        )):
        status_code = 400
        
    return JSONResponse(
        status_code=status_code,
        content={
            "detail" : str(exc)
        }
    )
    
async def unexpected_exception_handler(
    request: Request,
    exc: Exception
):
    logger.error("unexpected error : %s", exc)
    
    return JSONResponse(
        status_code=500,
        content={
            "detail": "An unexpected error occurred."
        }
    )