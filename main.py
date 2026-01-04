from fastapi import FastAPI, Depends, HTTPException
from pyexpat.errors import messages
from sqlalchemy.orm import Session
from typing import List
from db import  engine, get_db
from models import Employee
from schemas import EmployeeCreate, EmployeeResponse, EmployeeUpdate

app = FastAPI()

Employee.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return{"message": "Employee API is running"}

@app.post("/employees", response_model=EmployeeResponse)
def create_employee(
        employee: EmployeeCreate,
        db: Session = Depends(get_db),

):
    new_employee = Employee(
        first_name=employee.first_name,
        last_name=employee.last_name,
        phone_number=employee.phone_number,
        email=employee.email,
        gender=employee.gender,
    )
    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return new_employee


@app.get("/employees/{employee_id}", response_model=EmployeeResponse)
def get_employee(
        employee_id: int,
        db: Session = Depends(get_db),
):
    employee = db.query(Employee).filter(Employee.id == employee_id).first()

    if employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")

    return employee


@app.get("/employees", response_model=List[EmployeeResponse])
def get_all_employees(
        db: Session = Depends(get_db),
):
    employees = db.query(Employee).all()
    return employees


@app.put("/employees/{employee_id}", response_model=EmployeeResponse)
def update_employee(
        employee_id: int,
        employee: EmployeeUpdate,
        db: Session = Depends(get_db),
):
    existing_employee = db.query(Employee).filter(Employee.id == employee_id).first()

    if existing_employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")

    existing_employee.first_name = employee.first_name,
    existing_employee.last_name = employee.last_name,
    existing_employee.phone_number = employee.phone_number,
    existing_employee.gender = employee.gender

    db.commit()
    db.refresh(existing_employee)

    return existing_employee


@app.delete("/employees/{employee_id}")
def delete_employee(
        employee_id: int,
        user_id: int,
        db: Session = Depends(get_db),
):
    existing_employee = db.query(Employee).filter(Employee.id == employee_id).first()


    if employee_id != user_id:
        raise HTTPException(status_code=403, detail="You are note allowed to delete other employees")

    if existing_employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")

    db.delete(existing_employee)
    db.commit()
    return {"message":"Employee deleted successfully"}