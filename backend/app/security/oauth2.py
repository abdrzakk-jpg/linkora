

from typing import Annotated
from app.security.tokens import AccessToken
from app.schemas.TokenSchemas import TokenDataScheme
from fastapi import HTTPException, status, Depends, Cookie
from app.models import User
from app.db import get_db
from app.core import settings as env
from sqlalchemy.orm import Session



# take token from cookies directly 
def get_user(access_token: Annotated[str, Cookie()], db:Session = Depends(get_db)) -> User:
    credentials_exception = HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED,
            detail = "Could Not Validate Credentials",
            headers={"WWW-Authenticate": "Bearer"}
    )
    
    token_data:TokenDataScheme = AccessToken().verify_token(access_token,credentials_exception)
    
    user: User = db.query(User).filter(User.id == token_data.id).first()
    
    return user