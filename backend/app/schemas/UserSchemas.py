



from pydantic.networks import EmailStr
from pydantic.fields import Field
from datetime import date
from pydantic.main import BaseModel



# User Schmeas (For Req's & Res)

class UserSignUpSchema(BaseModel):
    email: EmailStr = Field(min_length=3)
    username: str = Field(min_length=3)
    password: str = Field(min_length=3)
    
class UserSignInSchema(BaseModel):
    username: str 
    password: str 
    remember: bool

class UserOut(BaseModel):
	username: str
	email: str
	joined_at: date
	avatar_filename: str
	created_urls_number: int 
	

	class Config:
		from_attributes = True