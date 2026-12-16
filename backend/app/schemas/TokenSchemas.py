



from datetime import datetime
from pydantic import BaseModel

class TokenScheme(BaseModel):
    token: str
    
class TokenDataScheme(BaseModel):
    id: str
    exp: datetime


class RefreshTokenScheme(BaseModel):
    token: str