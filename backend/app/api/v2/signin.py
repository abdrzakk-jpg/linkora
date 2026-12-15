


import argon2
from app.schemas.TokenSchemas import TokenScheme
from app.security.tokens import AccessToken, RefreshToken
from app.core import logger
from app.schemas.RequestSchemas import UserSignInSchema
from fastapi.responses import JSONResponse
from app.models import User
from fastapi.requests import Request
from fastapi import status, HTTPException, Depends
from fastapi import APIRouter
from sqlalchemy.orm import Session
from app.utils import src, check_pwd
from app.db import get_db
from app.core import  limiter



router = APIRouter(
    prefix="/v2"
)
file = src(__file__)

@router.post("/signin", status_code=status.HTTP_200_OK)
@limiter.limit("5/minute")
async def signin(request: Request, user: UserSignInSchema, db: Session = Depends(get_db)):
    try:
        
        check_credentials_query = db.query(User).filter(User.username == user.username)
        target_user = check_credentials_query.first()
        
        
        if target_user :
            pw_check = check_pwd(str(target_user.password), user.password)
            if pw_check:
                logger.success(f"<{file}>:: New Login Detected With Login-ID: [{target_user.id}]")
                token_data = {"id": str(target_user.id)}
                new_access_token: TokenScheme = AccessToken().create_token(token_data)
                new_refresh_token: TokenScheme = RefreshToken().create_token(token_data)
                
                response = JSONResponse(content={'detail': "Logged In Successfuly", "new_refresh_token":new_refresh_token.token}, status_code=status.HTTP_200_OK) # TODO: remove `new_refresh_token` key
                # send `aceess_token with cookies`
                response.set_cookie(
                    key="access_token",
                    value=new_access_token.token,
                    secure=False,
                    httponly=True,
                    samesite='lax',
                    path="/",
                    max_age= 60 * 30
                ) 
                # send `refresh_token with cookies`
                response.set_cookie(
                    key="refresh_token",
                    value=new_refresh_token.token,
                    secure=False,
                    httponly=True,
                    samesite='lax',
                    path="/",
                    max_age= 60 * 60 * 24 * 30 if int(user.remember) else None # remember==False ==> max_age=None ==> Remove after closing the Browser
                )
                if int(user.remember):
                    response.set_cookie(
                    key="remember",
                    value="1",
                    secure=False,
                    httponly=True,
                    samesite='lax',
                    path="/",
                    max_age= 60 * 60 * 24 * 30 # live long as `refresh_token` live
                )
                
                return response
            
        raise HTTPException(
            detail="Incorrect username or password",
            status_code=status.HTTP_401_UNAUTHORIZED
        )
        
        
    except HTTPException: 
        raise # raise HTTPException's
    except argon2.exceptions.VerifyMismatchError:
        raise HTTPException(
            detail="Incorrect username or password",
            status_code=status.HTTP_401_UNAUTHORIZED
        )
    except Exception as exc:
        logger.error(exc)
        raise HTTPException(
            detail="Unknokn Error Occured",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )