from pydantic import BaseModel ,Field , ConfigDict
from datetime import datetime , timezone

class TodoCreate(BaseModel):
    title : str = Field(min_length=3 ,max_length=100)
    description : str | None = None
    complete : bool = False


class TodoUpdate(BaseModel):
    title : str | None = Field(default=None , min_length=3 , max_length=100)
    description : str | None = None
    complete : bool | None = None


class TodoResponse(BaseModel):
    id : str
    title : str
    description : str | None
    complete : bool
    created_at : datetime

    model_config = ConfigDict(extra='ignore') #ignore extra feild data