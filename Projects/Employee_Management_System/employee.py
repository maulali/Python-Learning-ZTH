
class Employee:

    def __init__(self,emp_id: int,name: str,age: int,department: str,salary: float,email: str):

        self.emp_id = emp_id
        self.name = name
        self.age = age
        self.department = department
        self.salary = salary
        self.email = email

    def display_details(self):

        print("\n========== EMPLOYEE DETAILS ==========")

        print(f"Employee ID : {self.emp_id}")
        print(f"Name        : {self.name}")
        print(f"Age         : {self.age}")
        print(f"Department  : {self.department}")
        print(f"Salary      : {self.salary}")
        print(f"Email       : {self.email}")

    def update_salary(self, new_salary: float):

        self.salary = new_salary

        print("Salary updated successfully!")

    def to_dict(self):

        return {
            "emp_id": self.emp_id,
            "name": self.name,
            "age": self.age,
            "department": self.department,
            "salary": self.salary,
            "email": self.email
        }

    @classmethod
    def from_dict(cls, data: dict):

        return cls(
            emp_id=data["emp_id"],
            name=data["name"],
            age=data["age"],
            department=data["department"],
            salary=data["salary"],
            email=data["email"]
        )
