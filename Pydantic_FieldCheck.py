from pydantic import BaseModel, EmailStr, Field


class Product(BaseModel):
    title: str = Field(min_length=3, max_length=50)
    price: float = Field(gt=0, description="Must Greater than Zero")
    contact_email: EmailStr


item = Product(title="Laptop", price=69.69, contact_email="sales@example.com")
print(item)
print(item.model_dump())

class teacher(BaseModel):
    Name: str = Field(min_length=3, max_length=50)
    Salary: float = Field(gt=0, description="Must Greater than Zero")
    contact_email: EmailStr

item = teacher(
    Name="Sonal",
    Salary="12345",
    contact_email="abc@gmail.com")
print(item)
print(item.model_dump) 