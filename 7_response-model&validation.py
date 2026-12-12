
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

# Response Model
class StudentResponse(BaseModel):
    name: str
    age: int
    course: str
    cgpa: float


# Sample student data
students = [
    {
        "name": "Kunal",
        "age": 21,
        "course": "AIML",
        "cgpa": 9.0,
        "password": "secret123"
    },
    {
        "name": "Rahul",
        "age": 22,
        "course": "CSE",
        "cgpa": 8.5,
        "password": "secret456"
    }
]


@app.get("/")
def home():
    return {"message": "Student API"}


# Response validation using response_model
@app.get("/students", response_model=list[StudentResponse])
def get_students():
    return students


@app.get("/students/{student_id}", response_model=StudentResponse)
def get_student(student_id: int):
    return students[student_id]


@app.post("/students", response_model=StudentResponse)
def create_student(student: StudentResponse):
    return student
