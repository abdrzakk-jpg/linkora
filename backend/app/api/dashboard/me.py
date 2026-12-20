
from pydantic_core import Url
from typing import Any
from app.db import get_db
from sqlalchemy.orm.session import Session
from app.utils.colors import pyellow
from fastapi.requests import Request
from fastapi import status, HTTPException, Depends
from fastapi import APIRouter
from sqlalchemy.exc import OperationalError
from app.schemas import UserOut
from app.security import get_user
from app.models import User
from app.utils import src
from app.core.config import settings as env, redis, limiter


me_router = APIRouter()
file = src(__file__)
    

@me_router.get("/@me", status_code=status.HTTP_200_OK, response_model=UserOut)
@limiter.limit("20/minute")
async def me(request:Request, user:User = Depends(get_user)):
    "endpoint returns user informations"
    try:
        # search for cached version of user_data 
        cached_user_data = redis.hgetall(name=str(user.username)) # get cached url & its data
        if cached_user_data != {}:
            if cached_user_data.get("username") == user.username: # recheck with username
                cached_user_data.update({"created_urls_number": sum(1 for i in user.created_urls)})
                return UserOut(**cached_user_data)

        # if cache doesn't face the user before
        # update/add created_urls_number field 
        user.__dict__.update({"created_urls_number": sum(1 for i in user.created_urls)})

        response_model = UserOut(
            **user.__dict__,
        )

        # generate&prepare cache for next requests
        new_cache = response_model.model_dump(mode="json")
        redis.hset(name=str(user.username),
                   mapping=new_cache
        )

        return response_model


    except HTTPException : raise # ignore HTTPExceptions
    except OperationalError as e: #checks if the database had errors to connect/execute qureies
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable To Continue Due to Server Error's...."
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=e
        )

@me_router.get("/created_urls", status_code=status.HTTP_200_OK)
@limiter.limit("20/minute")
async def created_urls(request:Request, user:User = Depends(get_user), db: Session = Depends(get_db)):
    "endpoint to return the user created urls"
    try:
    
        user_query: User = db.query(User).filter(User.id == user.id).first()
        return user_query.created_urls
     
    except HTTPException : raise # ignore HTTPExceptions
    except OperationalError as e: #checks if the database had errors to connect/execute qureies
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable To Continue Due to Server Error's...."
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=e
        )