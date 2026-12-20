


from pydantic import ValidationError
from sqlalchemy.exc import IntegrityError
from app.core import logger
from app.schemas import UserSignUpSchema
from fastapi.responses import JSONResponse
from app.models import User
from fastapi.requests import Request
from fastapi import status, HTTPException, Depends
from fastapi import APIRouter
from sqlalchemy.orm import Session
from app.utils import src, hash_pwd
from app.db import get_db
from app.core.config import settings as env, limiter


signup_router = APIRouter()
file = src(__file__)

@signup_router.post("/signup", status_code=status.HTTP_201_CREATED)
@limiter.limit("5/minute")
async def signup(request: Request, user: UserSignUpSchema, db: Session = Depends(get_db)):
    "take user informations (username,email,password) and register it if no conflicts found"
    try:
        new_user = User(
            username = user.username,
            email = user.email,
            password = hash_pwd(user.password)
        )
        
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        
        logger.success(f"<{file}>:: New User Registred With ID: [{new_user.id}]")
        
        return JSONResponse(
            content={"detail": "Account Created Successfuly !"}
        )
    
    except ValidationError as exc:
        print(exc.errors())
        raise HTTPException(
            detail="Please Fill All Fields Correctly",
            status_code=status.HTTP_404_NOT_FOUND
        )
        
    except IntegrityError as exc: # Raise IF Either Email/username taken
        detail = "Account Creation Faild."
        error_code = exc.orig.pgcode
        if error_code == "23505": detail="Email/Username Is Already Taken !"
        
        logger.error(exc.detail)
        
        raise HTTPException(
            detail=detail,
            status_code=status.HTTP_409_CONFLICT
        )
    except Exception as exc:
        db.rollback()
        logger.error(exc)
        raise HTTPException(
            detail="Unknokn Error Occured",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
