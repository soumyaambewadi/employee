# test_employee.py

from employee import get_employee_details

def test_get_employee_details():
    # 1. Arrange – prepare sample data
    name = "John"
    emp_id = "E001"
    department = "IT"
    salary = 50000

    # 2. Expected formatted string
    expected_output = (
        "Employee Name: John\n"
        "Employee ID: E001\n"
        "Department: IT\n"
        "Salary: 50000"
    )

    # 3. Act – call the function
    actual_output = get_employee_details(name, emp_id, department, salary)

    # 4. Assert – compare actual and expected
    assert actual_output == expected_output
