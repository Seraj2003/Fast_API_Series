from fastapi import Depends, APIRouter, status
from src.students.dtos import StudentSchema , StudentResponseSchema
from sqlalchemy.orm import Session
from src.students import controller
from src.utils.db import get_db



student_router = APIRouter(prefix="/student")


@student_router.post("/send",  response_model=StudentResponseSchema,status_code=status.HTTP_201_CREATED)
def get_send(body: StudentSchema, db: Session = Depends(get_db)):
    return controller.get_send(body,db)

@student_router.get("/get",response_model=StudentResponseSchema,status_code=status.HTTP_200_OK)
def get_all_students(db: Session= Depends(get_db)):
    return controller.get_all_students(db)