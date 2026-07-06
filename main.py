from fastapi import FastAPI, HTTPException
from models import Employee
from typing import List

app = FastAPI()
employee_db:List[Employee]=[]

#1ST ENDPOINT TO READ ALL EMPLOYEE
@app.get('/employee', response_model=List[Employee])
def get_employees():
    return employee_db

@app.get('/employees/{emp_id}',response_model=Employee)
def get_employee(emp_id:int):
    for employee in employee_db:
        if employee.id ==emp.id:
            return employees_db[index]
        raise HTTPException(status_code=404,detail='employe NOT FOUND')

@app.post('/employees')
def add_employee(new_emp :Employee):
    for employee in employee_db:
        if employee.id == new_emp.id:
            raise HTTPException(status_code=400,detail='employee already exsist')
    employee_db.append(new_emp)
    return new_emp
    
@app.put("/update_employee")
def update_employee(emp_id: int, updated_employee: Employee):
    for index, employee in enumerate(employee_db):
        if employee.id == emp_id:
             employee_db[index] = updated_employee
             return updated_employee

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )

@app.delete('/delete_employee/{emp_id}')
def delete_employee(emp_id:int):
    for index , employee in enumerate(employee_db):
        if employee.id == emp_id:
            del employee_db[index]
            return {'message':"employee deleted"}
        raise HTTPException(status_code=404,detail='employee not found')
        

