#Pydantic BaseModel intoduction
from pydantic import BaseModel, EmailStr
from typing import Literal, List

class CustomerQuerry(BaseModel):
    name: str
    email:EmailStr
    query: str
    priority: str
    category:Literal['refund_request', 'information_request','other']
    is_complaint:bool
    tags:List[str]