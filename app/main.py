from fastapi import FastAPI, Depends
from app.users.router import router as users_router
from app.core.config import settings
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.database import get_db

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