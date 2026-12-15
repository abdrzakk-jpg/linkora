


from typing import Annotated
from fastapi.responses import JSONResponse
from app.schemas import TokenScheme
from pydantic import BaseModel
from app.security.tokens import RefreshToken, credentials_exception, AccessToken
from app.core import logger
from app.models import User
from fastapi.requests import Request
from fastapi import status, HTTPException, Depends, Cookie
from fastapi import APIRouter
from sqlalchemy.orm import Session
from app.utils import src
from app.db import get_db
from app.core import  limiter



router = APIRouter(
    prefix="/v2"
)
file = src(__file__)

class RefreshTokenScheme(BaseModel):
    token: str
    
@router.post("/refresh_token", status_code=status.HTTP_200_OK)
@limiter.limit("5/minute")
async def signin(request: Request, refresh_token: RefreshTokenScheme, remember: Annotated[str, Cookie()]='0'):
    "refresh token endpoint"
    try:
        token = RefreshToken()
        
        token_data = token.verify_token(refresh_token.token, credentials_exception).model_dump()
        
        if token_data: # if check refresh_token successded
            new_access_token: TokenScheme = AccessToken().create_token(token_data)
            new_refresh_token: TokenScheme = RefreshToken().create_token(token_data)
            
            response = JSONResponse(content={'detail': "Token Refreshed", "remember": remember}, status_code=status.HTTP_200_OK) # TODO: remove `new_refresh_token` key
            
            # send `aceess_token with cookies`
            response.set_cookie(
                key="access_token",
                value=new_access_token.token,
                secure=False,
                httponly=False,  
                samesite='lax',
                path="/"
            ) 
            # send `refresh_token with cookies`
            response.set_cookie(
                key="refresh_token",
                value=new_refresh_token.token,
                secure=False,
                httponly=False,
                samesite='lax',
                path="/",
                max_age= 60 * 60 * 24 * 30 if int(remember) else None 
            )
            if int(remember): # 1==True
                response.set_cookie(
                key="remember",
                value="1",
                secure=False,
                httponly=False,
                samesite='lax',
                path="/",
                max_age= 60 * 60 * 24 * 30 # live long as `refresh_token` live
            )
        
            return response
        raise credentials_exception
        
    except HTTPException: 
        raise # raise HTTPException's
    except Exception as exc:
        logger.error(exc)
        raise HTTPException(
            detail="Unknokn Error Occured",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )