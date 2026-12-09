#Validate Pydantic BaseModel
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
#print(user_input)

def validate_user_input(input_data):
    try:
        #attempt to create a UserInput instance from the provided data
        user_input= UserInput(**input_data)
        print(f"valid user input created:")
        print(f"{user_input.model_dump_json(indent=2)}")
        return user_input
    except ValidationError as e:
        #Capture and display validation errors in a readable format
        print(f"validation error occured:")
        for error in e.errors():
            print(f"  - {error['loc'][0]}: {error['msg']}")

#create a dictionary with missing query

input_data= {
    "name": "Joe User",
    "email": "joe.user@example.com",
    #"query": "I forgot my password"
}

validate_user_input(input_data)