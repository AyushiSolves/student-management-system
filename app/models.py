from sqlalchemy import Integer, String, text
from sqlalchemy.orm import DeclarativeBase, mapped_column


class Base(DeclarativeBase):
    pass


class Student(Base):
    __tablename__ = "students"

    roll_number = mapped_column(Integer, primary_key=True)
    name = mapped_column(String(100), nullable=False)
    email = mapped_column(String(100), nullable=True)
    branch = mapped_column(String(50), nullable=False)
    year = mapped_column(Integer, nullable=True, server_default=text("1"))