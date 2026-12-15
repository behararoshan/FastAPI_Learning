from fastapi import FastAPI,Depends,HTTPException
from sqlalchemy.orm import Session
from database import engine,Base,get_db
import models
from pydantic import BaseModel
from sqlalchemy import select


app = FastAPI()
Base.metadata.create_all(bind=engine)

# Request body validation
class BranchTable(BaseModel):
    branch_name:str
class StudentCreate(BaseModel):
    name:str
    age:str
    email:str 
    branch_id: int

@app.get("/student")
def get_student(db:Session=Depends(get_db)):
    stmt=select(models.Student)
    students=db.execute(stmt).scalars().all()
    return students

@app.get("/student/{student_id}")
def get_stu_id(student_id:int,db:Session=Depends(get_db)):
    smts=select(models.Student).where(models.Student.id==student_id)
    students=db.execute(smts).scalars().first()
    if students is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return students


# class StudentUpdate(BaseModel):
#     name: str
#     age: int
#     email: str
    


# @app.post("/branch")
# def creat_branch(branch:BranchTable,db:Session=Depends(get_db)):
#     new_branch=models.Branch(
#         branch_name=branch.branch_name
#     )
#     db.add(new_branch)
#     db.commit()
#     db.refresh(new_branch)

#     return new_branch
# @app.post("/branch")
# def create_branch(
#     branch: BranchTable,
#     db: Session = Depends(get_db)
# ):
#     new_branch = models.Branch(
#         branch_name=branch.branch_name
#     )

#     db.add(new_branch)
#     db.commit()
#     db.refresh(new_branch)

#     return new_branch


# @app.post("/students")
# def create_student(student:StudentCreate,db:Session = Depends(get_db)):
#     branch=db.query(models.Branch).filter(
#         models.Branch.branch_id==student.branch_id
#     ).first()

#     if branch is None:
#         raise HTTPException(
#             status_code=404,
#             detail="Branch not found"
#         )
    
#     new_student=models.Student(
#         name=student.name,
#         age=student.age,
#         email=student.email,
#         branch_id=student.branch_id

#     )
#     db.add(new_student)
#     db.commit()
#     db.refresh(new_student)

#     return new_student

# @app.get("/student")
# def get_student(db:Session=Depends(get_db)):
#     student=db.query(models.Student).all()
#     return student

# @app.get("/student/{student_id}")
# def gat_one_stu(student_id:int,db:Session = Depends(get_db)):
#     student=db.query(models.Student).filter(models.Student.id==student_id).first()
#     if student is None:
#         raise HTTPException(
#             status_code=404,
#             deatils="Student is not found"
#         )
#     return student



