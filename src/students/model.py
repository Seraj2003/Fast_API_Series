from sqlalchemy import Column,Integer,String
from src.utils.db import base

class StudentModel(base):
    __tablename__ = "student"
    roll_no = Column(Integer, primary_key= True)
    password = Column (String)
    name = Column(String)
    father_name = Column(String)
    batch = Column(Integer)