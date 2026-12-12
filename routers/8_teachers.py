from fastapi import APIRouter

router = APIRouter()

teachers = [
    {"id": 1, "name": "Amit", "subject": "Mathematics"},
    {"id": 2, "name": "Neha", "subject": "Computer Science"}
]

@router.get("/")
def get_teachers():
    return teachers

@router.get("/{teacher_id}")
def get_teacher(teacher_id: int):
    for teacher in teachers:
        if teacher["id"] == teacher_id:
            return teacher

    return {"message": "Teacher not found"}

@router.post("/")
def create_teacher(teacher: dict):
    teachers.append(teacher)
    return {
        "message": "Teacher created successfully",
        "teacher": teacher
    }
