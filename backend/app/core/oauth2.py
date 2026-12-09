

from app.schemas import Token, TokenData
from app.models import User
from sqlalchemy.orm import Session
from app.db import get_db
from sqlalchemy.sql.coercions import expect
from fastapi.security.oauth2 import OAuth2PasswordBearer
from fastapi import HTTPException, status, Depends
from time import sleep
from datetime import datetime, timedelta, timezone
import jwt

JWT_SECRET_PASSWORD = "19ad26132bd1a0182b0502f5385476fb"
JWT_ALGORITHM = "HS256"


def create_access_token(payload:dict):
    
    exp = datetime.now(timezone.utc) + timedelta(seconds=2)
    payload.update({"exp":exp})
    token = jwt.encode(payload=payload, key=JWT_SECRET_PASSWORD, algorithm=JWT_ALGORITHM)
    
    return token

def verify_token(token: Token, credentials_exception)->TokenData: # decode token & return token data
    try:
        decoded_token = jwt.decode(token.token, JWT_SECRET_PASSWORD, JWT_ALGORITHM)
        
        return TokenData(**decoded_token)
    except jwt.exceptions.ExpiredSignatureError:
        raise credentials_exception

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="signup") # `OAuth2PasswordBearer` take `token` from headers !

def get_user(token:Token = Depends(oauth2_scheme), db:Session = Depends(get_db)) -> User:
    credentials_exception = HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED,
            detail = "Could Not Validate Credentials",
            headers={"WWW-Authenticate": "Bearer"}
    )
    token_data:TokenData = verify_token(token, credentials_exception)
    
    user: User = db.query(User).filter(User.id == token_data.id).first()
    
    return user
