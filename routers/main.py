from fastapi import FastAPI
import importlib

app = FastAPI()

# Import modules with numeric filenames
students = importlib.import_module("9_students")
teachers = importlib.import_module("9_teachers")

# Register student router
app.include_router(
    students.router,
    prefix="/students",
    tags=["Students"]
)

# Register teacher router
app.include_router(
    teachers.router,
    prefix="/teachers",
    tags=["Teachers"]
)


@app.get("/")
def home():
    return {"message": "Student Management API"}
