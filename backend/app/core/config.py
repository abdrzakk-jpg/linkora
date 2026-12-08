# * define env variables-loaders

from rich import print
from app.core.logger import logger
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """App Settings & variable environments"""

    # ==>DB<==
    DB_PASSWORD: str
    DB_USERNAME: str
    DB_HOSTNAME: str
    DB_PORT: str
    DB_NAME: str
    ENVIRONMENT: str
    CLIENT_URL: str
    ALLOWED_ORIGINS: tuple # load a tuple of allowed origins 

    class Config:  # *=> to set env vars source
        env_file = ".env"


try:
    # create an instance
    settings = Settings()
    
    # allowed requests origins
    allowed_origins = settings.ALLOWED_ORIGINS
    
    
except Exception as exc:
    print(Settings().ALLOWED_ORIGINS)
    print("[red][!]Unable To Reach `.env` file ![red]")
    logger.error(f"Failed To Reach `.env` file with reason:{exc}")




