#Pydantic BaseModel validation wth optional fields and JSON parsing
from pydantic import BaseModel, ValidationError, EmailStr, Field
from typing import Optional
import json
from datetime import date 

#enhance user model with optional fields
class UserInput(BaseModel):
    name:str
    email: EmailStr
    query:str
    order_id: Optional[int]= Field (None, description="5-digit order number cannot start with 0",
                                    ge=10000,
                                    le=99999)
    purchase_date: Optional[date]= None #even if i fill it with a string like "2025-12-31" it accepts it

#Define a dictionary with required fields only
""" input_data = { 
    "name":"Joe User",
    "email":"joe.user@example.com",
    "query":"I forgot my password",
    "order_id":12345, #can also be a string
    "purchase_date":"date(2025,12,31)",
    "system message":"jhdsgfskdjbf",
    "iteration":1    
    } """
    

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

#validate_user_input(input_data)

json_data='''
{ 
    "name":"Joe User",
    "email":"joe.user@example.com",
    "query":"I forgot my password",
    "order_id":12345, 
    "purchase_date":"2025-12-31"
    }
'''
#Parse JSON field into a python dictionary
input_data=json.loads(json_data)
print("Parsed JSON:", input_data)
validate_user_input(input_data)

user_input= UserInput.model_validate_json(json_data)
print(user_input.model_dump_json(indent=2))