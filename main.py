from fastapi import FastAPI , HTTPException
from pydantic import BaseModel

app=FastAPI()
students = []


class Student(BaseModel):
    name: str
    branch: str
    year: int
    roll_number: int

@app.get("/about")
def home():
    return {"message": "Welcome to Student Management System"}

@app.post("/students")
def add_student(student: Student):
    students.append(student.model_dump())
    return {"message": "Student added successfully"}

@app.get("/students")
def get_students():
    return students

@app.get("/students/{roll_number}")
def get_student(roll_number: int):

    for student in students:
        if student["roll_number"] == roll_number:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )

@app.get("/filter-students")
def filter_students(branch: str = None, year: int = None):

    filtered_students = []

    for student in students:

        if branch and student["branch"] != branch:
            continue

        if year and student["year"] != year:
            continue

        filtered_students.append(student)

    return filtered_students

@app.put("/students/{roll_number}")
def update_student(roll_number: int, updated_student: Student):

    for index, student in enumerate(students):

        if student["roll_number"] == roll_number:

            students[index] = updated_student.model_dump()

            return {"message": "Student updated successfully"}

    return {"message": "Student not found"}

@app.delete("/students/{roll_number}")
def delete_student(roll_number: int):

    for index, student in enumerate(students):

        if student["roll_number"] == roll_number:
            students.pop(index)

            return {"message": "Student deleted successfully"}

    return {"message": "Student not found"}