from birdeye.models.employee import Employee


def test_employee_from_api_response():
    data = {
        "employeeId": "e123",
        "firstName": "David",
        "lastName": "Wood",
        "emailId": "david@test.com",
        "phone": "4424242424",
        "status": "active",
    }
    employee = Employee.model_validate(data)
    assert employee.employee_id == "e123"
    assert employee.first_name == "David"
    assert employee.email_id == "david@test.com"


def test_employee_serializes_to_camel():
    employee = Employee(employee_id="e1", first_name="Jane", last_name="Doe")
    data = employee.model_dump(by_alias=True, exclude_none=True)
    assert "employeeId" in data
    assert "firstName" in data
    assert "employee_id" not in data
