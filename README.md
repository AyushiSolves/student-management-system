# Student Management System

A backend application built using **Python, FastAPI, PostgreSQL and SQLAlchemy** to manage student records through RESTful APIs.

This project was developed incrementally, starting with basic API development and progressing towards database integration, ORM-based operations, modular architecture and automated API testing.

## Features

- Add new student records.
- Retrieve all student records.
- Search students using their roll number.
- Update existing student information.
- Delete student records.
- Validate incoming API requests using Pydantic.
- Handle database errors and duplicate roll numbers.
- Persist student records using PostgreSQL.
- Test API endpoints using Pytest.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | REST API development |
| PostgreSQL | Relational database |
| SQLAlchemy | ORM and database operations |
| Pydantic | Data validation and response schemas |
| Uvicorn | ASGI server |
| Pytest | Automated testing |
| HTTPX | API testing client |
| Git & GitHub | Version control |

## Project Architecture

The application follows a modular structure to separate database operations, data validation and API routes.

```text
student-management-system/
│
├── app/
│   ├── __init__.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── routes.py
│
├── tests/
│   ├── conftest.py
│   └── test_api.py
│
├── test_db.py
├── test_model.py
├── test_insert.py
├── test_read.py
├── test_update.py
├── test_delete.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

### Application Components

- **main.py:** Initializes the FastAPI application and registers API routes.
- **database.py:** Configures PostgreSQL connectivity and SQLAlchemy sessions.
- **models.py:** Defines SQLAlchemy database models.
- **schemas.py:** Defines Pydantic schemas for request validation and API responses.
- **routes.py:** Contains API endpoints and CRUD operations.
- **tests/:** Contains automated API tests and shared test configuration.

## Database

PostgreSQL is used for persistent storage.

The `students` table contains the following fields:

| Column | Data Type | Description |
|---|---|---|
| roll_number | INTEGER | Primary key |
| name | VARCHAR(100) | Student name |
| email | VARCHAR(100) | Student email |
| branch | VARCHAR(50) | Academic branch |
| year | INTEGER | Academic year |

SQLAlchemy ORM is used to interact with PostgreSQL instead of writing raw SQL queries for every application operation.

## API Endpoints

Base URL: `http://127.0.0.1:8000`

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/db-students` | Retrieve all students |
| GET | `/db-students/{roll_number}` | Retrieve a student by roll number |
| POST | `/db-students` | Add a new student |
| PUT | `/db-students/{roll_number}` | Update student information |
| DELETE | `/db-students/{roll_number}` | Delete a student |

### HTTP Status Codes

| Status Code | Meaning |
|---|---|
| 200 | Successful request |
| 404 | Student not found |
| 409 | Duplicate roll number |
| 422 | Request validation error |

Interactive API documentation is available through FastAPI Swagger UI at:

`http://127.0.0.1:8000/docs`

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/AyushiSolves/student-management-system.git
```

### 2. Navigate to the project directory

```bash
cd student-management-system
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
DB_PASSWORD=your_postgresql_password
DB_NAME=student_management
```

Create the PostgreSQL database:

```sql
CREATE DATABASE student_management;
```

The `students` table must also be created using the schema defined in the project.

**Important:** Never upload your `.env` file or database credentials to GitHub.

### 6. Run the application

```bash
uvicorn main:app --reload
```

Open:

`http://127.0.0.1:8000/docs`

## Automated Testing

Pytest and HTTPX are used to test API behaviour.

A separate PostgreSQL database is configured for automated testing to avoid modifying actual project records.

Create the test database:

```sql
CREATE DATABASE student_management_test;
```

Run the tests:

```bash
python -m pytest -v
```

Current automated tests cover:

- Retrieving all students.
- Handling requests for nonexistent students.
- Rejecting invalid input data.
- Handling duplicate student registration.

## Learning Experiments

The project also includes standalone Python scripts developed while learning SQLAlchemy and PostgreSQL.

| File | Learning Objective |
|---|---|
| test_db.py | Testing database connectivity |
| test_model.py | Understanding SQLAlchemy models |
| test_insert.py | Practising database insertion |
| test_read.py | Practising database retrieval |
| test_update.py | Practising database updates |
| test_delete.py | Practising database deletion |

These experiments demonstrate the progression from understanding individual database operations to integrating them into a FastAPI application.

## Project Goals

This project focuses on developing practical backend engineering skills, including:

- REST API development.
- Relational database management.
- Object Relational Mapping (ORM).
- Request validation and error handling.
- Modular backend architecture.
- Automated API testing.
- Version control using Git and GitHub.

## Author

**Ayushi**

GitHub: [@AyushiSolves](https://github.com/AyushiSolves)