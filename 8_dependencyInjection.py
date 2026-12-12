from fastapi import FastAPI, Depends

app = FastAPI()

# Dependency function
def common_parameters(page: int = 1, limit: int = 10):
    return {
        "page": page,
        "limit": limit
    }

# GET - Retrieve students
@app.get("/students")
def get_students(data: dict = Depends(common_parameters)):
    return {
        "message": "Student Data",
        "pagination": data
    }

# GET - Retrieve teachers
@app.get("/teachers")
def get_teachers(data: dict = Depends(common_parameters)):
    return {
        "message": "Teacher Data",
        "pagination": data
    }

# Home route
@app.get("/")
def home():
    return {
        "message": "Dependency Injection API"
    }
