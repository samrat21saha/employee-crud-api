from pydantic import BaseModel, EmailStr

class EmployeeCreate(BaseModel):
    first_name: str
    last_name: str
    phone_number: str
    email: EmailStr
    gender: str


class EmployeeUpdate(BaseModel):
    first_name: str
    last_name: str
    phone_number: str
    gender: str


class EmployeeResponse(BaseModel):
    id: int
    first_name: str
    last_name: str
    phone_number: str
    email: EmailStr
    gender: str