from pydantic import BaseModel, EmailStr, Field


class Student(BaseModel):
    name: str = (Field(min_length=3, max_length=50),)
    age: int = (Field(gte=18, description="Must be equal or greater 18"),)
    contact_email: EmailStr


stud = Student(
    name=input("Enter Name:"),
    age=int(input("Enter Age:")), 
    contact_email=input("Enter Email:"))

print(stud)
print(stud.model_dump)
