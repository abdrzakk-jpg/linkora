
#* Define Schema of Expected Inputs

from pydantic.fields import Field
from pydantic import BaseModel, HttpUrl, EmailStr


# url schema (for req&res)
class URL(BaseModel):
    """Default URL Schema"""
    
    url: HttpUrl
    valid: bool = False

# expected url-scheme input
class URLRequest(BaseModel):
    """Request Structure (url only)"""
    url: HttpUrl


# User Schmeas (For Req's & Res)

class UserSignUpSchema(BaseModel):
    email: EmailStr = Field(min_length=3)
    username: str = Field(min_length=3)
    password: str = Field(min_length=3)
    
class UserSignInSchema(BaseModel):
    username: str 
    password: str 
    remember: str # coz it sent by cookies(wich except only strings)