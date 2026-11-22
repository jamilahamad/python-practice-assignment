
# Employee Salary Management System

FILE_NAME = "employees.txt"


# Function 1: Add Employee
def add_employee(name, emp_id, salary):
    with open(FILE_NAME, "a") as file:
        file.write(f"{name} | {emp_id} | {salary}\n")

    return "Employee Added Successfully"


# Function 2: Read Employee Data
def read_employees():
    employees = []

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                employees.append(line.strip())

    except FileNotFoundError:
        return []

    return employees


# Function 3: View Employees
def view_employees():
    employees = read_employees()

    if not employees:
        print("\nNo Employee Found!")
    else:
        print("\n--- Employee Information ---")

        for employee in employees:
            print(employee)


# Main Function
def main():
    while True:
        print("\n1. Add Employee")
        print("2. View Employees")
        print("3. Exit")

        choice = input("\nChoose Option: ")

        if choice == "1":
            name = input("Enter Name: ")
            emp_id = input("Enter ID: ")
            salary = input("Enter Salary: ")

            result = add_employee(name, emp_id, salary)
            print("\n" + result)

        elif choice == "2":
            view_employees()

        elif choice == "3":
            print("\nThank You!")
            break

        else:
            print("\nInvalid Option! Try Again.")


# Program Execution
main()
