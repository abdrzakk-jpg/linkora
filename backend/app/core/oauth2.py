

from app.utils import pred, pblue
from app.utils.utils import src
from fastapi.security.oauth2 import OAuth2PasswordBearer
from fastapi import HTTPException, status, Depends, Cookie
from app.schemas import Token, TokenData
from app.models import User
from app.db import get_db
from app.core import settings as env, logger
from sqlalchemy.orm import Session
from datetime import datetime, timedelta, timezone
import jwt



file = src(__file__)
def create_access_token(payload:dict)->Token :
    if payload:
        exp = datetime.now(timezone.utc) + timedelta(minutes=30)
        payload.update({"exp":exp})
        token = jwt.encode(payload=payload, key=env.JWT_SECRET_PASSWORD, algorithm=env.JWT_ALGORITHM)
    
        return Token(token=token)
    raise ValueError("No PayLoad Provided !")

def verify_token(access_token: str , credentials_exception=Exception)->TokenData|None: # decode token & return token data
    pred(f"verify_token:{access_token}")
    if access_token :
        try:
            
            decoded_token = jwt.decode(jwt=access_token, key=env.JWT_SECRET_PASSWORD, algorithms=env.JWT_ALGORITHM)
            return TokenData(**decoded_token)

        except jwt.exceptions.ExpiredSignatureError: raise credentials_exception # if the token was expired
        except jwt.exceptions.InvalidSignatureError:  raise credentials_exception # if the signature was tampered(متلاعب فيه)
        except jwt.exceptions.DecodeError: raise credentials_exception
        except Exception as exc: 
            logger.error(f"<{file}>:: Unknokn Error Occured !\ndetails:{exc}")
        return None
    else: raise credentials_exception

# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="v2/signin") # `OAuth2PasswordBearer` take `token` from headers !

def get_user(access_token:str = Cookie(), db:Session = Depends(get_db)) -> User:
    pblue(access_token)
    credentials_exception = HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED,
            detail = "Could Not Validate Credentials",
            headers={"WWW-Authenticate": "Bearer"}
    )
    # pyrefly: ignore[bad-assignment]
    token_data:TokenData = verify_token(access_token, credentials_exception)
    
    pred(f"token_exp: {token_data.exp}")
    
    user: User = db.query(User).filter(User.id == token_data.id).first()
    
    return user