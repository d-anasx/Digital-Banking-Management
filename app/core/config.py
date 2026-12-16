from pydantic_settings import BaseSettings , SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME : str 
    APP_VERSION : str
    DATABASE_URL : str
    
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf_8",
        extra = "ignore"
    )
    
settings = Settings()