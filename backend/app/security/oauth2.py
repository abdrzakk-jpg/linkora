

from typing import Annotated
from .tokens import AccessToken
from .exceptions import credentials_exception
from app.schemas.TokenSchemas import TokenDataScheme
from fastapi import Depends, Cookie, HTTPException, status
from app.models import User
from app.db import get_db
from sqlalchemy.orm import Session





# take token from cookies directly 
def get_user(access_token: Annotated[str, Cookie()], db:Session = Depends(get_db)) -> User:
    if access_token.strip() != "":
        token_data:TokenDataScheme = AccessToken().verify_token(access_token,credentials_exception)
        
        user: User = db.query(User).filter(User.id == token_data.id).first()
        
        return user
    raise credentials_exception