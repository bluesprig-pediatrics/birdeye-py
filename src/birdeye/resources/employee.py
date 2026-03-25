"""Employee API resource (1 endpoint)."""

from __future__ import annotations

from birdeye.models.employee import Employee
from birdeye.resources._base import AsyncResource, SyncResource


class EmployeeResource(SyncResource):
    """Synchronous employee operations."""

    def get_employees(self, *, business_id: str) -> list[Employee]:
        """Get all employees for a business."""
        data = self._get(f"/v1/employee/{business_id}")
        if isinstance(data, list):
            return [Employee.model_validate(item) for item in data]  # type: ignore[misc]
        return []


class AsyncEmployeeResource(AsyncResource):
    """Asynchronous employee operations."""

    async def get_employees(self, *, business_id: str) -> list[Employee]:
        """Get all employees for a business."""
        data = await self._get(f"/v1/employee/{business_id}")
        if isinstance(data, list):
            return [Employee.model_validate(item) for item in data]  # type: ignore[misc]
        return []
