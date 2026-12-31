from sqlalchemy import select
from app.database import SessionLocal
from app.models import Student

with SessionLocal() as db:

    statement = select(Student).where(Student.roll_number == 106)

    student = db.scalars(statement).first()

    if student:
        student.branch = "CSE"

        db.commit()

        print("Student updated successfully!")

    else:
        print("Student not found!")