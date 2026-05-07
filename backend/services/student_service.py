from ..models.student import Student

async def get_student_by_id(student_id: int) -> Student:
    # placeholder implementation
    return Student(id=student_id, name="John Doe", grade=10, subject="Math", preferred_location="Seoul")
