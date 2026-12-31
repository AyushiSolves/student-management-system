from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_get_all_students():

    response = client.get("/db-students")

    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_student_not_found():

    response = client.get("/db-students/999999")

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Student not found"
    }

def test_create_student_invalid_data():

    response = client.post(
        "/db-students",
        json={
            "roll_number": 108,
            "name": "Ayushi"
        }
    )

    assert response.status_code == 422    

def test_create_duplicate_student(sample_student):

    response = client.post(
        "/db-students",
        json=sample_student
    )

    assert response.status_code == 409


    assert response.json() == {
        "detail": "A student with this roll number already exists"
    }    