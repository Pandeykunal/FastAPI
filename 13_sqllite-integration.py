import sqlite3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# 1. Connect to SQLite database
conn = sqlite3.connect("students.db", check_same_thread=False)
cursor = conn.cursor()

# 2. Create table if it doesn't exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    course TEXT NOT NULL
)
""")

conn.commit()

# 3. Pydantic model
class Student(BaseModel):
    name: str
    age: int
    course: str

# 4. Home route
@app.get("/")
def home():
    return {"message": "Student Management API"}

# 5. Insert student record
@app.post("/students")
def add_student(student: Student):

    cursor.execute(
        "INSERT INTO students (name, age, course) VALUES (?, ?, ?)",
        (student.name, student.age, student.course)
    )

    conn.commit()

    return {
        "message": "Student added successfully",
        "student_id": cursor.lastrowid
    }

# 6. Retrieve all students
@app.get("/students")
def get_students():

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    return students

# 7. Retrieve student by ID
@app.get("/students/{student_id}")
def get_student(student_id: int):

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student

# 8. Delete student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()

    if cursor.rowcount == 0:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {"message": "Student deleted successfully"}