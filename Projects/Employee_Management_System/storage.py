
import json
from pathlib import Path

from employee import Employee

FILE_PATH = Path(__file__).parent / "employees.json"

def load_employees() -> list[Employee]:

    try:
        with open(FILE_PATH, "r", encoding="utf-8") as file:

            data = json.load(file)

            return [
                Employee.from_dict(emp)
                for emp in data
            ]

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("Warning: JSON file is empty or invalid.")
        return []

def save_employees(employees: list[Employee]):

    data = [
        emp.to_dict()
        for emp in employees
    ]

    with open(FILE_PATH, "w", encoding="utf-8") as file:

        json.dump(data, file, indent=4)

    print("Employee data saved successfully!")