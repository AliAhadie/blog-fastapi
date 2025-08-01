from pydantic import BaseModel
from pydantic import Field
from pydantic import EmailStr

class UserBase(BaseModel):
    name: str = Field(min_length=3,max_length=50)
    email: str = Field(min_length=3,max_length=50)
    password: str = Field(min_length=8,max_length=50)

