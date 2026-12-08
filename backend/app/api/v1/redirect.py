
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
from app.core.config import settings as cfg


router = APIRouter(
    prefix="/v1"
)
file = src(__file__)

@router.get("/re/{id}", status_code=status.HTTP_307_TEMPORARY_REDIRECT)
async def redirecting(id: str,  req: Request, db: Session = Depends(get_db)):
    """ Redirect The to original URL """
    
    try:
        id_query:models.Url = db.query(models.Url).filter(models.Url.id == id).first()
        # check the id validation
        if id_query is None:
            logger.info(f"<{file}>:: Requested NotFound ID: [{id}]")
            # redirect user to "404-NotFound" page in client-side
            return RedirectResponse(f"{req.url.scheme}://{cfg.CLIENT_URL}/re/{id}")
        
        logger.info(f"<{file}>:: Redirect destnation: [{id_query.id}]--to->[{id_query.long_url}]")
        return RedirectResponse(str(id_query.long_url))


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