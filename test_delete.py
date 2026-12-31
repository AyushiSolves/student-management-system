from sqlalchemy import select
from app.database import SessionLocal
from app.models import Student

with SessionLocal() as db:

    statement = select(Student).where(Student.roll_number == 106)

    student = db.scalars(statement).first()

    if student:
        db.delete(student)

        db.commit()

        print("Student deleted successfully!")

    else:
        print("Student not found!")