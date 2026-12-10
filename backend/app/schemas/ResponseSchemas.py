
#* Define Schema of Expected Outputs 

from app.schemas.TokenSchemas import Token
from pydantic import BaseModel
from .RequestSchemas import URL


class Response(URL):
    ...
    
    
class SignUpResponse(BaseModel):
    
    access_token: str
    token_type  : str