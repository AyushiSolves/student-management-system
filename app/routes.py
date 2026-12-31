from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Student as StudentDB
from app.schemas import Student, StudentResponse


router = APIRouter()


# GET - Fetch all students
@router.get("/db-students", response_model=list[StudentResponse])
def get_db_students(db: Session = Depends(get_db)):

    statement = select(StudentDB)
    students = db.scalars(statement).all()

    return students


# GET - Fetch one student
@router.get("/db-students/{roll_number}", response_model=StudentResponse)
def get_one_student(roll_number: int, db: Session = Depends(get_db)):

    statement = select(StudentDB).where(
        StudentDB.roll_number == roll_number
    )

    student = db.scalars(statement).first()

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return student


# POST - Add a student
@router.post("/db-students", response_model=StudentResponse)
def create_db_student(student: Student, db: Session = Depends(get_db)):

    new_student = StudentDB(
        roll_number=student.roll_number,
        name=student.name,
        email=student.email,
        branch=student.branch,
        year=student.year
    )

    try:
        db.add(new_student)
        db.commit()
        db.refresh(new_student)

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="A student with this roll number already exists"
        )

    return new_student


# PUT - Update a student
@router.put("/db-students/{roll_number}", response_model=StudentResponse)
def update_db_student(
    roll_number: int,
    updated_student: Student,
    db: Session = Depends(get_db)
):

    statement = select(StudentDB).where(
        StudentDB.roll_number == roll_number
    )

    student = db.scalars(statement).first()

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    student.name = updated_student.name
    student.email = updated_student.email
    student.branch = updated_student.branch
    student.year = updated_student.year

    db.commit()
    db.refresh(student)

    return student


# DELETE - Delete a student
@router.delete("/db-students/{roll_number}")
def delete_db_student(roll_number: int, db: Session = Depends(get_db)):

    statement = select(StudentDB).where(
        StudentDB.roll_number == roll_number
    )

    student = db.scalars(statement).first()

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(student)
    db.commit()

    return {"message": "Student deleted successfully"}