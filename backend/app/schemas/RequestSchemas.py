
#* Define Schema of Expected Inputs

from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from pydantic import BaseModel, HttpUrl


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
    email: str
    username: str
    password: str
    
class UserSignInSchema(OAuth2PasswordRequestForm):
    username: str
    password: str