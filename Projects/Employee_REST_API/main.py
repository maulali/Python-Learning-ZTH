
from fastapi import FastAPI, HTTPException, status

import database

from models import Employee
from schemas import EmployeeCreate, EmployeeUpdate, EmployeeResponse


app = FastAPI(
    title="Employee Management API",
    description="Employee CRUD REST API using FastAPI",
    version="1.0.0"
)


# 1. CREATE EMPLOYEE - POST
@app.post(
    "/employees",
    response_model=EmployeeResponse,
    status_code=status.HTTP_201_CREATED
)
def create_employee(employee_data: EmployeeCreate):

    for emp in database.employees:
        if emp.email == employee_data.email:
            raise HTTPException(
                status_code=400,
                detail="Email already exists"
            )

    new_employee = Employee(
        emp_id=database.next_employee_id,
        name=employee_data.name,
        age=employee_data.age,
        department=employee_data.department,
        salary=employee_data.salary,
        email=employee_data.email
    )

    database.employees.append(new_employee)
    database.next_employee_id += 1

    return new_employee.to_dict()


# 2. READ ALL EMPLOYEES - GET
@app.get(
    "/employees",
    response_model=list[EmployeeResponse]
)
def get_all_employees():

    return [emp.to_dict() for emp in database.employees]


# 3. READ SINGLE EMPLOYEE - GET
@app.get(
    "/employees/{emp_id}",
    response_model=EmployeeResponse
)
def get_employee(emp_id: int):

    for emp in database.employees:
        if emp.emp_id == emp_id:
            return emp.to_dict()

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )


# 4. UPDATE EMPLOYEE - PUT
@app.put(
    "/employees/{emp_id}",
    response_model=EmployeeResponse
)
def update_employee(emp_id: int, employee_data: EmployeeUpdate):

    for emp in database.employees:
        if emp.emp_id == emp_id:

            for other_emp in database.employees:
                if other_emp.emp_id != emp_id and other_emp.email == employee_data.email:
                    raise HTTPException(
                        status_code=400,
                        detail="Email already exists"
                    )

            emp.name = employee_data.name
            emp.age = employee_data.age
            emp.department = employee_data.department
            emp.salary = employee_data.salary
            emp.email = employee_data.email

            return emp.to_dict()

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )


# 5. DELETE EMPLOYEE - DELETE
@app.delete("/employees/{emp_id}")
def delete_employee(emp_id: int):

    for emp in database.employees:
        if emp.emp_id == emp_id:
            database.employees.remove(emp)

            return {
                "message": "Employee deleted successfully",
                "emp_id": emp_id
            }

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )
