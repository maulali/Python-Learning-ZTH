
from employee import Employee
from manager import EmployeeManager

def main():

    manager = EmployeeManager()

    while True:

        print("\n================================")
        print("     EMPLOYEE MANAGEMENT SYSTEM")
        print("================================")

        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search Employee")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Calculate Average Salary")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()

        # ADD EMPLOYEE
        if choice == "1":

            try:
                emp_id = int(input("Enter Employee ID: "))
                name = input("Enter Name: ").strip()
                age = int(input("Enter Age: "))
                department = input("Enter Department: ").strip()
                salary = float(input("Enter Salary: "))
                email = input("Enter Email: ").strip()

                if emp_id <= 0 or age <= 0 or salary < 0:
                    print("ID and age must be positive; salary cannot be negative.")
                    continue

                if not all([name, department, email]):
                    print("Name, department and email are required.")
                    continue

                employee = Employee(
                    emp_id,
                    name,
                    age,
                    department,
                    salary,
                    email
                )

                manager.add_employee(employee)

            except ValueError:
                print("Please enter valid numeric values!")

        # VIEW EMPLOYEES
        elif choice == "2":

            manager.view_employees()

        # SEARCH EMPLOYEE
        elif choice == "3":

            try:
                emp_id = int(input("Enter Employee ID: "))

                manager.search_employee(emp_id)

            except ValueError:
                print("Invalid Employee ID!")

        # UPDATE EMPLOYEE
        elif choice == "4":

            try:
                emp_id = int(input("Enter Employee ID: "))
                name = input("Enter New Name: ").strip()
                department = input("Enter New Department: ").strip()
                salary = float(input("Enter New Salary: "))

                if not name or not department or salary < 0:
                    print("Enter valid employee details!")
                    continue

                manager.update_employee(
                    emp_id,
                    name,
                    department,
                    salary
                )

            except ValueError:
                print("Please enter valid values!")

        # DELETE EMPLOYEE
        elif choice == "5":

            try:
                emp_id = int(input("Enter Employee ID: "))

                manager.delete_employee(emp_id)

            except ValueError:
                print("Invalid Employee ID!")

        # AVERAGE SALARY
        elif choice == "6":

            manager.calculate_average_salary()

        # EXIT
        elif choice == "7":

            print("Thank you for using Employee Management System!")
            break

        else:

            print("Invalid choice! Please select 1 to 7.")

if __name__ == "__main__":
    main()