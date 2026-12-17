from fastapi import Request
from fastapi.responses import JSONResponse
import logging
from app.core.exceptions import DBMSException

logger = logging.getLogger(__name__)

async def dbms_exception_handler(
    request: Request,
    exc : DBMSException
):
    if exc.__class__.__name__ in [
        "UserNotFoundException",
        "RoleNotFoundException"
    ]:
        status_code = 404
    
    elif exc.__class__.__name__ in [
        "UserAlreadyExistsException",
        "RoleAlreadyExistsException"
    ]:
        status_code = 409
    
    else : 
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