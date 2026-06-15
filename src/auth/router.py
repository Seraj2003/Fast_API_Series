from fastapi import Depends, APIRouter
from src.auth.dtos import LoginSchema,RegisterSchema, RegisterResponseSchema
from src.utils.db import get_db
from sqlalchemy.orm import session
from src.auth import controller
auth_router = APIRouter(prefix="/auth")


@auth_router.post("/login")
async def login(body:LoginSchema, db: session = Depends(get_db)):
    return controller.get_login(body,db)


@auth_router.post("/register",response_model=RegisterResponseSchema)
async def register(body:RegisterSchema,db: session = Depends(get_db)):
    return controller.get_register(body,db)