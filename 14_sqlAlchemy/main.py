
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, ConfigDict

from database import engine, get_db
from models import Base, Student

app = FastAPI()

# Create database tables
Base.metadata.create_all(bind=engine)


# Pydantic request/response model
class StudentSchema(BaseModel):
    name: str
    age: int
    course: str


class StudentResponse(StudentSchema):
    id: int

    model_config = ConfigDict(from_attributes=True)


# Home route
@app.get("/")
def home():
    return {"message": "SQLAlchemy with FastAPI"}


# POST - Insert student
@app.post("/students", response_model=StudentResponse)
def add_student(student: StudentSchema, db: Session = Depends(get_db)):

    new_student = Student(
        name=student.name,
        age=student.age,
        course=student.course
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


# GET - Retrieve all students
@app.get("/students", response_model=list[StudentResponse])
def get_students(db: Session = Depends(get_db)):

    students = db.query(Student).all()

    return students


# GET - Retrieve student by ID
@app.get("/students/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# DELETE - Delete student
@app.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    db.delete(student)
    db.commit()

    return {"message": "Student deleted successfully"}
