# employee.py

def get_employee_details(name, emp_id, department, salary):
    """
    Accepts employee details and returns a formatted string.
    
    Parameters:
        name (str): Employee name
        emp_id (str): Employee ID
        department (str): Department name
        salary (float or int): Salary amount
        
    Returns:
        str: Formatted string with all employee details
    """
    formatted_details = (
        f"Employee Name: {name}\n"
        f"Employee ID: {emp_id}\n"
        f"Department: {department}\n"
        f"Salary: {salary}"
    )
    return formatted_details


# Optional: This block is only for manual checking (not required for pytest)
if __name__ == "__main__":
    # Sample data
    name = "John"
    emp_id = "E001"
    department = "IT"
    salary = 50000

    # Call the function and print the result
    result = get_employee_details(name, emp_id, department, salary)
    print(result)
