from sqlalchemy import select
from app.database import SessionLocal
from app.models import Student

with SessionLocal() as db:

    statement = select(Student).where(Student.roll_number == 116)

    student = db.scalars(statement).first()

    if student:
        print("Student found!")
        print("Name:", student.name)
        print("Email:", student.email)
        print("Branch:", student.branch)
        print("Year:", student.year)

    else:
        print("Student not found!")