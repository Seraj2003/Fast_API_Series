
from src.students.dtos import StudentSchema
from sqlalchemy.orm import Session
from src.students.model import StudentModel
from fastapi import HTTPException, status


def get_send(body: StudentSchema, db:Session):
    student = db.query(StudentModel). filter(StudentModel.roll_no == body.roll_no).first()
    if student:
        raise HTTPException(404, detail=f"Student with roll no {body.roll_no} already Exsists")
        
    new_student =  StudentModel(
        roll_no = body.roll_no,
        name= body.name,
        password = body.password,
        father_name= body.father_name,
        batch=body.batch
    )
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student


def get_all_students(db:Session):
    all = db.query(StudentModel).all()

    if not all:
        raise HTTPException(detail="Student Not Found")
    return {
        "satatus":"All Student Fetched",
        "data":all
    }