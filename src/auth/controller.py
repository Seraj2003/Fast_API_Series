from sqlalchemy.orm import session
from fastapi import HTTPException
from src.auth.dtos import LoginSchema, RegisterSchema
from src.students.model import StudentModel
from pwdlib import PasswordHash
from jose import jwt
from src.utils.pydantic_settings import settings

password_hash = PasswordHash.recommended()

def get_hash_password(password):
    return password_hash.hash(password)

def get_login(body:LoginSchema,db:session):
    user = db.query(StudentModel).filter(StudentModel.roll_no == body.roll_no).first()

    if not user:
        raise HTTPException(404,detail="Student Not Register")
    hash = get_hash_password(body.password)
    print(settings.S_KEY);
    
    token = jwt.encode({"userId":body.roll_no,"exp":"3m"},settings.S_KEY,"HS256" )
    print(token)
    # if user.password != body.password :
    #     raise HTTPException(404,detail="Invalid Password")
    
    return {
        "status":"Login Succcessfuly",
        "token":token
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