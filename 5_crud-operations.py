
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

class Student(BaseModel):
    name: str
    age: int = Field(gt=0, lt=100)
    course: str
    cgpa: float = Field(ge=0, le=10)

students = {
    1: {"name": "Kunal", "age": 22, "course": "AIML", "cgpa": 9.18},
    2: {"name": "Rahul", "age": 21, "course": "CSE", "cgpa": 8.5}
}

# CREATE - POST
@app.post("/students")
def create_student(student_id: int, student: Student):
    if student_id in students:
        raise HTTPException(status_code=409, detail="Student already exists")

    students[student_id] = student.model_dump()

    return {
        "message": "Student created successfully",
        "student_id": student_id,
        "student": students[student_id]
    }


# READ ALL - GET
@app.get("/students")
def get_students():
    return students


# READ ONE - GET
@app.get("/students/{student_id}")
def get_student(student_id: int):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")

    return students[student_id]


# UPDATE - PUT
@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")

    students[student_id] = student.model_dump()

    return {
        "message": "Student updated successfully",
        "student": students[student_id]
    }


# DELETE - DELETE
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")

    del students[student_id]

    return {"message": "Student deleted successfully"}
