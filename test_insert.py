from app.database import SessionLocal
from app.models import Student

# Create a database session
db = SessionLocal()

# Create a student object
new_student = Student(
    roll_number=106,
    name="Ayushi",
    email="ayushi@gmail.com",
    branch="CSBS",
    year=1
)

# Add student to session
db.add(new_student)

# Save changes to PostgreSQL
db.commit()

print("Student added successfully!")

# Close session
db.close()