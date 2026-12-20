# a collection of endpoints that 


from starlette.staticfiles import StaticFiles
from sqlalchemy.orm.session import Session
from typing import Annotated
from sqlalchemy.exc import IntegrityError
from app.core import logger
from fastapi.requests import Request
from fastapi.responses import FileResponse
from fastapi import status, HTTPException, Depends, status
from fastapi import APIRouter
from app.db import get_db
from app.core.config import limiter
from typing import Annotated
from pathlib import Path
from urllib.parse import urljoin




resource_provider = APIRouter()

# define resources locations on app 
ROOT_PATH = Path(__file__).parents[3]
RESOURCES_PATH = ROOT_PATH.joinpath('resources')
USERS_RESOURCES = RESOURCES_PATH.joinpath('users')
USERS_AVATARS = USERS_RESOURCES.joinpath('avatars')

def get_resource(folder: Path, resource_name:str):
    "return resource by provide its folder+its_name "
    
    resource = folder.joinpath(resource_name)
    try:
        if resource.exists():
            return resource.resolve().as_posix()
        else:
            raise HTTPException(
                detail="Requested Resource Not Found",
                status_code = status.HTTP_404_NOT_FOUND
            )
    except HTTPException: raise
    except Exception as exc:
        logger.error(exc)
        raise HTTPException(
            detail="Unknokn Error Occured",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
    )

def get_avatar(avatar:str): 
    "return avatar by name"
    return get_resource(USERS_AVATARS, avatar)

# mount /avatars to `USERS_AVATARS`
resource_provider.mount('/avatars', StaticFiles(directory=USERS_AVATARS.resolve().as_posix()), name='avatars')

@resource_provider.post("/avatars", status_code=status.HTTP_200_OK)
@limiter.limit("50/minute")
async def avatars_provider(request: Request, avatar: Annotated[str, Depends(get_avatar)], db: Session = Depends(get_db)):
    "return requetsed avatar"
    
    try:
        return FileResponse(path=avatar)

    except HTTPException: raise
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
        logger.error(exc)
        raise HTTPException(
            detail="Unknokn Error Occured",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


