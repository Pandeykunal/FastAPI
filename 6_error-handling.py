from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI()

# =====================================================
# HTTP STATUS CODES AND ERROR HANDLING IN FASTAPI
# =====================================================

# HTTP Status Codes:
# These are 3-digit codes returned by the server to indicate
# the result of an HTTP request.

# 1xx - Informational
# 2xx - Success
# 3xx - Redirection
# 4xx - Client Errors
# 5xx - Server Errors

# Important HTTP Status Codes:
#
# 200 OK                  -> Request successful
# 201 CREATED             -> New resource created successfully
# 204 NO CONTENT          -> Successful request, no response body
# 400 BAD REQUEST         -> Invalid request
# 401 UNAUTHORIZED        -> Authentication required or failed
# 403 FORBIDDEN           -> User does not have permission
# 404 NOT FOUND           -> Requested resource does not exist
# 409 CONFLICT            -> Resource already exists / conflict
# 422 UNPROCESSABLE       -> Request data failed validation
# 500 INTERNAL SERVER     -> Unexpected server-side error
# 503 SERVICE UNAVAILABLE -> Server temporarily unavailable


# =====================================================
# HTTPException
# =====================================================

# HTTPException is used to manually generate HTTP errors.
#
# Syntax:
# raise HTTPException(
#     status_code=404,
#     detail="Student not found"
# )
#
# status_code -> HTTP error code returned to client
# detail      -> Message explaining the error
#
# raise stops normal execution of the function.
# FastAPI automatically converts HTTPException into
# an HTTP response.


# =====================================================
# STATUS MODULE
# =====================================================

# FastAPI provides the status module for readable
# HTTP status code constants.
#
# status.HTTP_200_OK       -> 200
# status.HTTP_201_CREATED  -> 201
# status.HTTP_404_NOT_FOUND -> 404
# status.HTTP_409_CONFLICT -> 409
#
# Using named constants makes code easier to read
# than writing numeric status codes directly.


# =====================================================
# PYDANTIC MODEL
# =====================================================

class Student(BaseModel):
    name: str
    age: int = Field(gt=0, lt=100)
    course: str
    cgpa: float = Field(ge=0, le=10)


# =====================================================
# TEMPORARY STUDENT STORAGE
# =====================================================

students = {
    1: {"name": "Kunal", "age": 22, "course": "AIML", "cgpa": 9.18},
    2: {"name": "Rahul", "age": 21, "course": "CSE", "cgpa": 8.5}
}


# =====================================================
# CREATE - POST
# =====================================================

# 201 CREATED -> Returned when a new student is created.
# 409 CONFLICT -> Returned when student ID already exists.

@app.post("/students", status_code=status.HTTP_201_CREATED)
def create_student(student_id: int, student: Student):

    if student_id in students:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Student already exists"
        )

    students[student_id] = student.model_dump()

    return {
        "message": "Student created successfully",
        "student_id": student_id,
        "student": students[student_id]
    }


# =====================================================
# READ ALL - GET
# =====================================================

# 200 OK -> Returned by default when the request succeeds.

@app.get("/students")
def get_students():
    return students


# =====================================================
# READ ONE - GET
# =====================================================

# 404 NOT FOUND -> Returned when the requested student
# does not exist.

@app.get("/students/{student_id}")
def get_student(student_id: int):

    if student_id not in students:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    return students[student_id]


# =====================================================
# UPDATE - PUT
# =====================================================

# PUT replaces the existing student's complete details.
# 404 NOT FOUND -> Returned if student ID does not exist.

@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):

    if student_id not in students:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    students[student_id] = student.model_dump()

    return {
        "message": "Student updated successfully",
        "student": students[student_id]
    }


# =====================================================
# DELETE - DELETE
# =====================================================

# 404 NOT FOUND -> Returned if student ID does not exist.
# 200 OK -> Returned when student is successfully deleted.

@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    if student_id not in students:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    del students[student_id]

    return {
        "message": "Student deleted successfully"
    }


# =====================================================
# AUTOMATIC VALIDATION ERRORS
# =====================================================

# FastAPI uses Pydantic to validate request data automatically.
#
# Example:
# If CGPA = 15, but allowed range is 0-10,
# FastAPI automatically returns 422 Unprocessable Content.
#
# We do not need to manually raise HTTPException
# for normal Pydantic validation errors.


# =====================================================
# IMPORTANT STATUS CODE SUMMARY
# =====================================================

# POST  -> 201 Created
# GET   -> 200 OK
# PUT   -> 200 OK
# DELETE -> 200 OK
#
# Student not found       -> 404 Not Found
# Student already exists  -> 409 Conflict
# Invalid request data    -> 422 Unprocessable Content
# Unexpected server error -> 500 Internal Server Error
#
# NOTE:
# HTTPException handles errors manually.
# Pydantic + FastAPI handle request validation automatically.