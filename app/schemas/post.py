from pydantic import BaseModel
from pydantic import Field

class PostBase(BaseModel):
    title: str = Field(min_length=3,max_length=50)
    content: str = Field(min_length=3,max_length=50)


