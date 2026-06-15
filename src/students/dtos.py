from pydantic import BaseModel

class StudentSchema(BaseModel):
    roll_no: int
    password:str
    name: str
    father_name: str
    batch: int


class StudentResponseSchema(BaseModel):
    roll_no:int
    name:str
    batch:int 
    model_config = {
        "from_attributes": True
    }
    