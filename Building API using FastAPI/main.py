from fastapi import FastAPI,HTTPException
from models import Employee
from typing import List

employee_db:List[Employee]=[]

app=FastAPI()

# 1.Read all employees
@app.get("/employees",response_model=List[Employee])
def get_employee():
    return employee_db

# 2.Read Specific Data of Employee
@app.get("/employees/{emp_id}",response_model=Employee)
def get_employee(emp_id:int):
    for index,employee in enumerate(employee_db):
        if employee.id==emp_id:
            return employee_db[index]
    raise HTTPException(status_code=404,detail="Employee Not Found")

# 3.Create the data
@app.post("/employees",response_model=Employee)
def add_data(new_emp:Employee):
    for emp in employee_db:
        if emp.id==new_emp.id:
            raise HTTPException(status_code=404,detail="Employee already exists.")
    employee_db.append(new_emp)
    return new_emp

# 4.update employee
@app.put("/employee/{emp_id}",response_model=Employee)
def update_employee(emp_id:int,updated_emp:Employee):
    for index,emp in enumerate(employee_db):
        if emp_id==emp.id:
            employee_db[index]=updated_emp
            return updated_emp
    raise HTTPException(status_code=404,detail="Employee not found")

# 5.delete employee
@app.delete("/employees/{emp_id}")
def delete_employee(emp_id:int):
    for index,emp in enumerate(employee_db):
        if emp.id==emp_id:
            del employee_db[index]
            return {"message":"employee deleted sucessfully"}
    raise HTTPException(status_code=404,detail="Employee Not Found")