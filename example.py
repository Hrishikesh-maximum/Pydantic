from pydantic import BaseModel, EmailStr, Field


class Student(BaseModel):
    name: str = (Field(min_length=3, max_length=50),)
    age: int = (Field(gte=18, description="Must be equal or greater 18"),)
    contact_email: EmailStr


stud = Student(name="Amit", age="20", contact_email="abc@gmail.com")

print(stud)
print(stud.model_dump)
