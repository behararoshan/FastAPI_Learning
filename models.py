from sqlalchemy import Column, Integer, String,ForeignKey,Table
from sqlalchemy.orm import relationship
from database import Base



class Branch(Base):
    __tablename__="branches"

    branch_id=Column(Integer,primary_key=True,index=True)
    branch_name=Column(String)

    students=relationship("Student",back_populates="branch")

class Student(Base):

    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    age = Column(Integer)
    email = Column(String)
    phone = Column(String, nullable=True)

    branch_id=Column(Integer,ForeignKey("branches.branch_id"))

    branch= relationship("Branch",back_populates="students")
