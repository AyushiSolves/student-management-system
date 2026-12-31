from app.models import Student, Base

print("Table name:", Student.__tablename__)

print("\nColumns:")
for column in Student.__table__.columns:
    print(column.name, "->", column.type)

print("\nPrimary key:")
print(Student.__table__.primary_key)