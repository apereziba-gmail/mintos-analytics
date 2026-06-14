from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # Database
    database_url: str = "mysql+aiomysql://mintos_user:mintos_password@mariadb:3306/mintos_db"
    
    # JWT
    jwt_secret_key: str = "your-secret-key-change-in-production"
    jwt_algorithm: str = "HS256"
    jwt_expiration_hours: int = 24
    
    # API
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    
    # CORS
    cors_origins: list = ["http://localhost:3000", "http://localhost"]
    
    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()
