from pydantic_settings import BaseSettings
from pydantic import Field
from typing import List
import os
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    """Configurações centralizadas da aplicação"""
    
    # Informações da API
    APP_NAME: str = Field(default="API Template")
    APP_DESCRIPTION: str = Field(default="Template de API REST com FastAPI e PostgreSQL")
    APP_VERSION: str = Field(default="0.1.0")
    
    # Banco de dados
    DATABASE_URL: str = Field(
        default="postgresql://user:password@localhost:5432/dbname"
    )
    
    # CORS - parse como lista JSON
    ALLOWED_ORIGINS: List[str] = Field(
        default=[
            "http://localhost",
            "http://localhost:3000",
            "http://localhost:8000",
            "http://localhost:8080",
        ]
    )
    
    # Ambiente
    ENVIRONMENT: str = Field(default="development")
    DEBUG: bool = Field(default=True)
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
