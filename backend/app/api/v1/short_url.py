


from app.utils.colors import pyellow, pgreen
from app.utils.utils import src
from fastapi import APIRouter, Depends, HTTPException, status, Request
from app.utils.url_ops import valid_url, gen_url_id, create_redirect_url
from app import models
from app.models import Url
from app.db.src import get_db
from app.schemas import  Response, URL
from sqlalchemy.orm.session import Session
from sqlalchemy.exc import OperationalError
from app.core.logger import logger
from app.core.config import limiter, redis


router = APIRouter(
    prefix="/v1"
)
file = src(__file__)

@router.post("/sh", status_code=status.HTTP_201_CREATED, response_model=Response)
@limiter.limit("15/minute")
async def url_short( request: Request, db: Session = Depends(get_db), url: URL = Depends(valid_url)):
    # Create New Redirect-URL
    try:
        base_url = request.base_url._url # base url 
        url_string = url.url.unicode_string()
        cached_url:dict = redis.hgetall(name=url_string) # get cached url & its data
        pgreen(f"{cached_url}")
        if cached_url.get("id"): # return saved url by ID
            pyellow("RETURNED FROM CACHE !")
            return Response(
                url=create_redirect_url(base_url, id=cached_url.get("id")).url.unicode_string(), 
                valid=bool(cached_url.get("valid")),
                status_code=status.HTTP_100_CONTINUE
            )
        
        
        query_search = db.query(Url).filter(Url.long_url == url_string).first()
        
        # if the url is already registered
        if query_search is not None:
            logger.info(f"<{file}>:: URL Already Registred as: [{query_search.id}] --to-> [{url_string}]")
            
            redis.hset(url_string, mapping={
                "id": str(query_search.id), 
                "valid": int(query_search.valid) ## replace False=0, True=1, then in reconvert to `bool` on fetch-proccess
            })
            
            return Response(
                url = create_redirect_url(base_url, str(query_search.id)).url.unicode_string(),
                valid=bool(query_search.valid),
                status_code=status.HTTP_100_CONTINUE
            )
            
        #* create new URL-obj
        url_model = models.Url(
            long_url = url_string,
            valid = url.valid,
            id = gen_url_id()
        )
        
        #* add URL-obj to db
        db.add(url_model)
        db.commit()
        db.refresh(url_model)
        
        #* collect url parts & final check
        new_url = create_redirect_url(base_url, str(url_model.id)).url.unicode_string()
        
        logger.success(f"<{file}>:: New URL Registred with ID: [{url_model.id}]--to->[{url_string}]")
        
        redis.hset(url_string, mapping={
            "id": str(url_model.id),
            "valid": int(url.valid)
        },)
        
        
        return Response(
            url = new_url,
            valid=url.valid
        )
        
        
    except HTTPException : raise
    except OperationalError as e: #checks if the database had errors to connect/execute qureies
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable To Create URL Due to Server Error's...."
        )
    
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=e
        )