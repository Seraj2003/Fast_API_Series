from sqlalchemy.orm import session
from fastapi import HTTPException
from src.auth.dtos import LoginSchema, RegisterSchema
from src.students.model import StudentModel

def get_login(body:LoginSchema,db:session):
    user = db.query(StudentModel).filter(StudentModel.roll_no == body.roll_no).first()

    if not user:
        raise HTTPException(404,detail="Student Not Register")
    
    if user.password != body.password :
        raise HTTPException(404,detail="Invalid Password")
    return {
        "status":"Login Succcessfuly"
    }

def get_register(body:RegisterSchema, db : session):
    student = db.query(StudentModel).filter(StudentModel.roll_no == body.roll_no).first()

    if student:
        raise HTTPException(404, detail=f"Student Already Registered")
    
    new_student = StudentModel(
        name = body.name,
        roll_no = body.roll_no,
        password = body.password,
        batch = body.batch,
        father_name = body.father_name
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)


    return new_student