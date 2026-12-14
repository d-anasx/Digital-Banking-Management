from fastapi import FastAPI
from app.users.router import router as users_router
from app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION
    
)

@app.get("/health")

def health_check():
    return{
        "status" : "healthy",
        "message": "api is running"
    }

app.include_router(users_router)