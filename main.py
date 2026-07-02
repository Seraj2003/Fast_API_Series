from fastapi import FastAPI, Depends
from src.utils.pydantic_settings import settings
from sqlalchemy.orm import session
from src.students.model import StudentModel
from src.utils.db import base, engine, get_db
from pydantic import BaseModel
#import routers
from src.students.router import student_router
from src.auth.router import auth_router
from contextlib import asynccontextmanager
from fastapi.responses import HTMLResponse , FileResponse
import time
#services

from src.utils.redis_client import redis
# @asynccontextmanager
# async def lifespan(app: FastAPI):
#     print("Application Starting..")

#     app.state.message = "database connected"

#     yield

#     print("Application shutdown ")
#     print("database closed")
@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.redis = redis

    print("Redis Connected")

    yield

    await app.state.redis.aclose()
    print("Redis Closed")



app=FastAPI(lifespan=lifespan)
base.metadata.create_all(bind=engine)


@app.get("/")
async def home():
    start = time.perf_counter()
    await redis.hset("cart:1",mapping = {
        "name":"seraj",
        "age":32,
        "sex":"m"
    })
    await redis.set("name", "Seraj")
    value = await redis.get("name")
    value2 = await redis.hgetall("cart:1")
    end = time.perf_counter()
    print(end-start)
    return {"name": value, "profile": value2 ,  "response_time": f"{end - start:.6f} sec"}

path_file = r"C:\Users\SERAJ\Videos\movies\Dhurandhar 2 - The Revenge (2026) Bollywood Hindi(DD5.1-224Kbps) Movie HD 1080p ESub.mkv"

@app.get("/get")
async def get_file():
    return FileResponse(path_file) 

class DataInput(BaseModel):
    description: str
    data: bytes

    model_config = {"val_json_bytes": "base64"}

# Code here omitted 👈


@app.post("/data")
def post_data(body: DataInput):
    content = body.data.decode("utf-8")
    print(body.data)
    return {"description": body.description, "content": content}    

app.include_router(student_router)

app.include_router(auth_router)