
from app.utils.colors import pyellow
from sqlalchemy.exc import OperationalError
from fastapi.requests import Request
from app.core.logger import logger
from app.utils.utils import src
from fastapi import status, HTTPException, Depends
from fastapi.responses import RedirectResponse
from fastapi import APIRouter
from app import models
from app.db.src import get_db
from sqlalchemy.orm import Session
from app.core.config import settings as cfg, redis
from app.core.config import limiter



router = APIRouter(
    prefix="/v1"
)
file = src(__file__)

@router.get("/re/{id}", status_code=status.HTTP_307_TEMPORARY_REDIRECT)
@limiter.limit("20/minute")
async def redirecting(id: str,  request: Request, db: Session = Depends(get_db)):
    """ Redirect The to original URL """
    
    try:
        long_url = redis.get(id)
        if long_url: # return saved url by ID
            return RedirectResponse(url=str(long_url), status_code=status.HTTP_307_TEMPORARY_REDIRECT)
        
        id_query:models.Url = db.query(models.Url).filter(models.Url.id == id).first()
        
        # check the id validation
        if id_query is None:
            logger.info(f"<{file}>:: Requested NotFound ID: [{id}]")
            # redirect user to "404-NotFound" page in client-side
            return RedirectResponse(f"{request.url.scheme}://{cfg.CLIENT_URL}/re/{id}", status_code=status.HTTP_307_TEMPORARY_REDIRECT)
        
        redis.set(id, str(id_query.long_url), ex=60) # add the id to cache & save for 60s 
        
        logger.info(f"<{file}>:: Redirect destnation: [{id_query.id}]--to->[{id_query.long_url}]")
        return RedirectResponse(str(id_query.long_url), status_code=status.HTTP_307_TEMPORARY_REDIRECT)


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