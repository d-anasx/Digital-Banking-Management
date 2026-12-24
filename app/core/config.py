from pydantic_settings import BaseSettings , SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME : str 
    APP_VERSION : str
    DATABASE_URL : str
    
    
    JWT_SECRET_KEY : str
    JWT_ALGORITHM: str = "HS256"
    
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    # Gemini AI Configuration
    GEMINI_API_KEY: str

    GEMINI_MODEL: str = "gemini-2.5-flash"

    GEMINI_TEMPERATURE: float = 0.7
    GEMINI_MAX_OUTPUT_TOKENS: int = 1024
    
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf_8",
        extra = "ignore"
    )
    
settings = Settings()