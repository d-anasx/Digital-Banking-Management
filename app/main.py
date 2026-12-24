from fastapi import FastAPI, Depends
from app.users.router import router as users_router
from app.roles.router import router as roles_router
from app.core.config import settings
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.database import get_db
from app.core.exceptions import DBMSException
from app.core.exception_handlers import (dbms_exception_handler, unexpected_exception_handler)

from app.assignments.router import router as assignments_router
from app.accounts.router import router as accounts_router
from app.transactions.router import router as transactions_router
from app.auth.router import router as auth_router
from app.assistant.router import router as assistant_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION
    
)

@app.get("/health")

def health_check():
    return{
        "status" : "healthy",
        "app" :  settings.APP_NAME
    }
    
@app.get('/health/db')
def database_health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    
    return {
        "status" : "connected"
    }

app.include_router(users_router)
app.include_router(roles_router)

app.add_exception_handler(
    DBMSException,
    dbms_exception_handler
)

app.add_exception_handler(
    Exception,
    unexpected_exception_handler
)

app.include_router(assignments_router)
app.include_router(accounts_router)
app.include_router(transactions_router)
app.include_router(auth_router)
app.include_router(assistant_router)