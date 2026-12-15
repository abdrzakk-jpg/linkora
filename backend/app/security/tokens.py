

from fastapi import HTTPException, status
import jwt
from datetime import timedelta, timezone, datetime
from abc import ABC
from typing import abstractmethod
from app.schemas.TokenSchemas import TokenDataScheme, TokenScheme
from app.core import settings as env



credentials_exception = HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED,
            detail = "Could Not Validate Credentials",
            headers={"WWW-Authenticate": "Bearer"}
)
class Token(ABC):
    def __init__(self): ...
        
    @abstractmethod
    def create_token(self, payload:dict) ->TokenScheme:
        pass
        
    @abstractmethod
    def verify_token(self, token:str, credentials_exception:Exception) ->TokenDataScheme:
        pass


class AccessToken(Token):
    def __init__(self):...
    def create_token(self, payload:dict):
        
        if payload:
            exp = datetime.now(timezone.utc) + timedelta(minutes=30)
            payload.update({"exp":exp})
            token = jwt.encode(payload=payload, key=env.JWT_SECRET_PASSWORD, algorithm=env.JWT_ALGORITHM)
            return TokenScheme(token=token)
            
        raise ValueError("No PayLoad Provided !")

    def verify_token(self, token: str , credentials_exception:Exception) ->TokenDataScheme: 
        if token :
            try:
                decoded_token = jwt.decode(jwt=token, key=env.JWT_SECRET_PASSWORD, algorithms=env.JWT_ALGORITHM)
                return TokenDataScheme(**decoded_token)
        
            except jwt.exceptions.ExpiredSignatureError: raise credentials_exception # if the token was expired
            except jwt.exceptions.InvalidSignatureError:  raise credentials_exception # if the signature was tampered(متلاعب فيه)
            except jwt.exceptions.DecodeError: raise credentials_exception
            except Exception as exc: 
                raise credentials_exception
        else: raise credentials_exception




class RefreshToken(AccessToken):
    def __init__(self):...
    def create_token(self, payload:dict):
        if payload:
            exp = datetime.now(timezone.utc) + timedelta(seconds=15) # TODO: FIX AFTER TESTING 
            payload.update({"exp":exp})
            token = jwt.encode(payload=payload, key=env.JWT_SECRET_PASSWORD, algorithm=env.JWT_ALGORITHM)
            return TokenScheme(token=token)
            
        raise ValueError("No PayLoad Provided !")

    def verify_token(self, token: str , credentials_exception:Exception )->TokenDataScheme: # the same verifing proccess
        try:
              return super().verify_token(token, credentials_exception)
        except jwt.exceptions.ExpiredSignatureError:
            raise #//