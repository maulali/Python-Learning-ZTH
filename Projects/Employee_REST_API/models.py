class Employee:
    
    def __init__(self,emp_id:int,name:str,age:int,departement:str,salary:float,email:str):
        self.emp_id = emp_id
        self.name = name
        self.age = age 
        self.departement = departement
        self.salary = salary
        self.email = email
        
        
    def to_dict(self):
        return {
            "emp_id": self.emp_id,
            "name": self.name,
            "age": self.age,
            "department": self.departement,
            "salary": self.salary,
            "email": self.email
        }

employee = Employee(101, "Rahul", 25, "IT", 45000, "rahul@gmail.com")

print(employee.to_dict())