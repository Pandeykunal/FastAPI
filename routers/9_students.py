from fastapi import APIRouter

router = APIRouter()

students = [
    {"id": 1, "name": "Kunal", "course": "AIML"},
    {"id": 2, "name": "Rahul", "course": "CSE"}
]

@router.get("/")
def get_students():
    return students

@router.get("/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student

    return {"message": "Student not found"}

@router.post("/")
def create_student(student: dict):
    students.append(student)
    return {
        "message": "Student created successfully",
        "student": student
    }
