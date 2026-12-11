# Import FastAPI class from the fastapi library
from fastapi import FastAPI

# Create an instance of the FastAPI application
app = FastAPI()


# BASIC ROUTE
# @app.get("/") registers a GET endpoint at the root URL.
# GET is an HTTP method used to retrieve data from the server.
@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}


# PATH PARAMETER: INTEGER
# {student_id} is a dynamic path parameter.
# FastAPI extracts its value from the URL.
# student_id: int tells FastAPI to convert and validate it as an integer.
#
# Example URL: http://127.0.0.1:8000/students/101
@app.get("/students/{student_id}")
def get_student(student_id: int):
    return {
        "student_id": student_id,
        "name": "Kunal",
        "course": "B.Tech AIML"
    }


# PATH PARAMETER: STRING
# {course_name} is a dynamic path parameter.
# course_name: str tells FastAPI that the extracted value must be a string.
#
# Example URL: http://127.0.0.1:8000/courses/Python
@app.get("/courses/{course_name}")
def get_course(course_name: str):
    return {
        "course": course_name,
        "message": "Course found"
    }


# MULTIPLE PATH PARAMETERS
# We can define multiple dynamic parameters in a single URL.
# FastAPI extracts each parameter and passes it to the function.
#
# Example URL: http://127.0.0.1:8000/marks/101/Mathematics
#
# student_id = 101 (integer)
# subject = "Mathematics" (string)
@app.get("/marks/{student_id}/{subject}")
def get_marks(student_id: int, subject: str):
    return {
        "student_id": student_id,
        "subject": subject,
        "marks": 85
    }