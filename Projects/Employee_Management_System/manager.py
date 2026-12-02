
from employee import Employee
from storage import load_employees, save_employees

class EmployeeManager:

    def __init__(self):

        self.employees = load_employees()

    # CREATE
    def add_employee(self, employee: Employee):

        for emp in self.employees:

            if emp.emp_id == employee.emp_id:
                print("Employee ID already exists!")
                return

        self.employees.append(employee)

        save_employees(self.employees)

        print("Employee added successfully!")

    # READ ALL
    def view_employees(self):

        if not self.employees:
            print("No employees found!")
            return

        for emp in self.employees:
            emp.display_details()

    # SEARCH
    def search_employee(self, emp_id: int):

        for emp in self.employees:

            if emp.emp_id == emp_id:

                emp.display_details()
                return

        print("Employee not found!")

    # UPDATE
    def update_employee(
        self,
        emp_id: int,
        name: str,
        department: str,
        salary: float
    ):

        for emp in self.employees:

            if emp.emp_id == emp_id:

                emp.name = name
                emp.department = department
                emp.salary = salary

                save_employees(self.employees)

                print("Employee updated successfully!")
                return

        print("Employee not found!")

    # DELETE
    def delete_employee(self, emp_id: int):

        for emp in self.employees:

            if emp.emp_id == emp_id:

                self.employees.remove(emp)

                save_employees(self.employees)

                print("Employee deleted successfully!")
                return

        print("Employee not found!")

    # AVERAGE SALARY
    def calculate_average_salary(self):

        if not self.employees:
            print("No employee records available!")
            return

        total_salary = sum(
            emp.salary for emp in self.employees
        )

        average = total_salary / len(self.employees)

        print(f"Average Salary: {average:.2f}")