import os

# Select the test database before importing the application
os.environ["DB_NAME"] = "student_management_test"

from app.database import engine, SessionLocal
from app.models import Base, Student


# Reset the test database tables
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)


# Add one known student for testing
with SessionLocal() as db:
    test_student = Student(
        roll_number=101,
        name="Test Student",
        email="test@gmail.com",
        branch="CSBS",
        year=1
    )

    db.add(test_student)
    db.commit()

import pytest

@pytest.fixture
def sample_student():
    return {
        "roll_number": 101,
        "name": "Test Student",
        "email": "test@gmail.com",
        "branch": "CSBS",
        "year": 1
    }    