from pydantic import BaseModel, ValidationError, EmailStr
import json

class UserInput(BaseModel):
    name:str
    email: EmailStr
    query:str

user_input= UserInput(
    name="Joe User",
    email="joe.user@example.com",
    query="I forgot my password"
)
print(user_input)