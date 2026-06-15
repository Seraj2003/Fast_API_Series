from pydantic import BaseModel

class LoginSchema(BaseModel):
    roll_no: int
    password:str


class RegisterSchema(BaseModel):
    name:str
    batch:int
    father_name:str
    roll_no:int
    email: str
    password:str


class RegisterResponseSchema(BaseModel):
    name:str
    roll_no:int
    email: str
    father_name:str
    batch:int