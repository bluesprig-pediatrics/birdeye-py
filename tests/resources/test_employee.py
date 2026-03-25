import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.employee import Employee
from birdeye.resources.employee import AsyncEmployeeResource, EmployeeResource

BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestEmployeeResourceSync:
    @respx.mock
    def test_get_employees(self):
        respx.get(f"{BASE_URL}/v1/employee/123").respond(
            200,
            json=[
                {"employeeId": "e1", "firstName": "David", "lastName": "Wood"},
                {"employeeId": "e2", "firstName": "Jane", "lastName": "Doe"},
            ],
        )
        resource = EmployeeResource(_sync_transport())
        result = resource.get_employees(business_id="123")
        assert isinstance(result, list)
        assert len(result) == 2
        assert isinstance(result[0], Employee)
        assert result[0].employee_id == "e1"

    @respx.mock
    def test_get_employees_empty(self):
        respx.get(f"{BASE_URL}/v1/employee/999").respond(200, json=[])
        resource = EmployeeResource(_sync_transport())
        result = resource.get_employees(business_id="999")
        assert result == []

    @respx.mock
    def test_get_employees_non_list_response(self):
        respx.get(f"{BASE_URL}/v1/employee/998").respond(200, json={})
        resource = EmployeeResource(_sync_transport())
        result = resource.get_employees(business_id="998")
        assert result == []


class TestEmployeeResourceAsync:
    @respx.mock
    async def test_get_employees(self):
        respx.get(f"{BASE_URL}/v1/employee/456").respond(200, json=[{"employeeId": "e3", "firstName": "Bob"}])
        resource = AsyncEmployeeResource(_async_transport())
        result = await resource.get_employees(business_id="456")
        assert isinstance(result, list)
        assert result[0].employee_id == "e3"

    @respx.mock
    async def test_get_employees_empty(self):
        respx.get(f"{BASE_URL}/v1/employee/999").respond(200, json={})
        resource = AsyncEmployeeResource(_async_transport())
        result = await resource.get_employees(business_id="999")
        assert result == []
