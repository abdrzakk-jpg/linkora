

from fastapi import HTTPException
from datetime import timedelta, timezone, datetime
from typing import abstractmethod
from app.schemas.TokenSchemas import TokenDataScheme, TokenScheme
from app.core import settings as env
from abc import ABC
import jwt



class Token(ABC):
    def __init__(self): ...
        
    @abstractmethod
    def create_token(self, payload:dict) ->TokenScheme:
        pass
        
    @abstractmethod
    def verify_token(self, token:str, credentials_exception:HTTPException) ->TokenDataScheme: # make creden's with Type `HTTPException` to access var `detail`
        pass

# access token class
class AccessToken(Token):
    def __init__(self):...
    def create_token(self, payload:dict):
        
        if payload:
            exp = datetime.now(timezone.utc) + timedelta(seconds=20)
            payload.update({"exp":exp})
            token = jwt.encode(payload=payload, key=env.JWT_SECRET_PASSWORD, algorithm=env.JWT_ALGORITHM)
            return TokenScheme(token=token)
            
        raise ValueError("No PayLoad Provided !")

    def verify_token(self, token: str , credentials_exception:HTTPException) ->TokenDataScheme: 
        if token :
            try:
                decoded_token = jwt.decode(jwt=token, key=env.JWT_SECRET_PASSWORD, algorithms=env.JWT_ALGORITHM)
                return TokenDataScheme(**decoded_token)
            # add more details to raised exceptions ==> understand the refuse reason
            except jwt.exceptions.ExpiredSignatureError: 
                credentials_exception.detail="Token Expired"
                raise credentials_exception # if the token was expired
            except jwt.exceptions.InvalidSignatureError: 
                credentials_exception.detail="Invalid Signature"
                raise credentials_exception # if the signature was tampered(متلاعب فيه)
            except jwt.exceptions.DecodeError: 
                credentials_exception.detail="Tampered Token"
                raise credentials_exception
            except Exception as exc: 
                raise credentials_exception
        else: raise credentials_exception



# refresh token class
class RefreshToken(AccessToken):
    def __init__(self):...
    def create_token(self, payload:dict):
        if payload:
            exp = datetime.now(timezone.utc) + timedelta(seconds=30) # TODO: FIX AFTER TESTING 
            payload.update({"exp":exp})
            token = jwt.encode(payload=payload, key=env.JWT_SECRET_PASSWORD, algorithm=env.JWT_ALGORITHM)
            return TokenScheme(token=token)
            
        raise ValueError("No PayLoad Provided !")

    def verify_token(self, token: str , credentials_exception:HTTPException )->TokenDataScheme: # the same verifing proccess
        try:
              return super().verify_token(token, credentials_exception)
        except jwt.exceptions.ExpiredSignatureError:
            raise #//