from pydantic import BaseModel, Field
from typing import Literal

class User(BaseModel):
    name:str = Field(examples=["johndoe"])
    gender:Literal["M","F"] 


class PaginateAndShort(BaseModel):
    limit:int | None = None
    offset:int | None = None
    order_by : Literal["created_at","updated_at"]