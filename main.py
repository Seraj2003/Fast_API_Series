from fastapi import FastAPI, Depends
from src.utils.pydantic_settings import settings
from sqlalchemy.orm import session
from src.students.model import StudentModel
from src.utils.db import base, engine, get_db

#import routers
from src.students.router import student_router
from src.auth.router import auth_router
from contextlib import asynccontextmanager


# @asynccontextmanager
# async def lifespan(app: FastAPI):
#     print("Application Starting..")

#     app.state.message = "database connected"

#     yield

#     print("Application shutdown ")
#     print("database closed")


app=FastAPI()
base.metadata.create_all(bind=engine)


app.include_router(student_router)

app.include_router(auth_router)