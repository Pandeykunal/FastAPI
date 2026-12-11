# Import FastAPI to create API endpoints
from fastapi import FastAPI

# BaseModel: Used to create Pydantic models.
# Field: Used to define additional validation rules.
# EmailStr: Used to validate email address format.
from pydantic import BaseModel, Field, EmailStr


# Create FastAPI application instance
app = FastAPI()


# PYDANTIC MODEL:
# Defines the structure and validation rules for incoming student data.
# FastAPI uses this model to validate the request body automatically.
class Student(BaseModel):
    name: str
    age: int = Field(gt=0, lt=100)
    email: EmailStr
    course: str
    cgpa: float = Field(ge=0, le=10)

# GET ENDPOINT:
# Handles requests to the root URL.
@app.get("/")
def home():
    return {"message": "Student Registration API"}

# POST ENDPOINT:
# Used to receive and process new student registration data.
@app.post("/students")
def register_student(student: Student):

    # 'student' contains the validated request body.
    # Return a success message along with the student details.
    # FastAPI automatically serializes the Pydantic model into JSON.
    return {
        "message": "Student registered successfully",  # 'student' contains the validated request body.
        "student": student                             # Return a success message along with the student details.
    }                                                  # FastAPI automatically serializes the Pydantic model into JSON.
        