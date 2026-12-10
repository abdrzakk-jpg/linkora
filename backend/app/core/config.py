# * define config variables-loaders


from slowapi.util import get_remote_address
from slowapi import Limiter
from rich import print
from .logger import logger
from pydantic_settings import BaseSettings
from pydantic import ValidationError
from redis import Redis
from redis.exceptions import AuthenticationError

class Settings(BaseSettings):
    """App Settings & variable environments"""

    # ==>DB<==
    DB_PASSWORD: str
    DB_USERNAME: str
    DB_HOSTNAME: str
    DB_PORT: str
    DB_NAME: str
    # ==>APP<==
    ENVIRONMENT: str
    CLIENT_URL: str
    # ==>REDIS<==
    REDIS_PASSWORD: str 
    REDIS_PORT: int 
    REDIS_HOST: str 
    REDIS_URL: str 
    # ==>JWT<==
    JWT_SECRET_PASSWORD:str
    JWT_ALGORITHM :str
    
    class Config:  # *=> to set env vars source
        env_file = ".env"


try:
    # create an instance
    settings = Settings()
    
    # allowed requests origins
    allowed_origins = [settings.CLIENT_URL]
    
    # redis url
    REDIS_URI=settings.REDIS_URL
    
    # redis instance (to add cache support to endpoints)
    redis = Redis(
        host=settings.REDIS_HOST,
        port=settings.REDIS_PORT,
        decode_responses=True,
        password=settings.REDIS_PASSWORD
    )

    if not redis.ping(): # check redis connection
        raise ConnectionError()
    
    
    limiter = Limiter( # create Limiter Instance
            key_func=get_remote_address,
            storage_uri=REDIS_URI
    )
    

    logger.success("App Configuration's Loaded !")
    
except AuthenticationError as exc:
    print(f"[red][!]REDIS:Faild To AUTHENTICATE\ndetails:{exc} ![red]")
    
except ValidationError as exc:
    print("[red][!]Unable To Reach `.env` file ![red]")
    logger.error(f"Failed To Reach `.env` file with reason:{exc}")

except ConnectionError as exc:
    print("[red][!]Can not Connect To Redis !, did you run it docker container ? [red]")
    logger.error(f"Redis Refuesd To Connect, more details:{exc}")

except Exception as exc:
    print(f"[red][!]Unknown Error Occured!\ndetails:{exc}[/red]")
    logger.error(f"[!]Unknown Error Occured!\ndetails:{exc}")