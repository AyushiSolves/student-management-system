from pydantic import BaseModel, ConfigDict


class Student(BaseModel):
    roll_number: int
    name: str
    email: str | None = None
    branch: str
    year: int | None = 1


class StudentResponse(Student):
    model_config = ConfigDict(from_attributes=True)