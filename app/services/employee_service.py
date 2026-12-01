from app.core.exceptions import EmployeeAlreadyExistsException, EmployeeNotFoundException
from app.models.employee import Employee
from app.repositories.employee_repository import EmployeeRepository
from app.schemas.employee import EmployeeCreate, EmployeeUpdate


class EmployeeService:
    """Business-logic layer: enforces rules and raises domain exceptions."""

    def __init__(self, repository: EmployeeRepository):
        self.repository = repository

    def get_all_employees(self) -> list[Employee]:
        return self.repository.get_all()

    def get_employee_by_id(self, eid: int) -> Employee:
        employee = self.repository.get_by_id(eid)
        if employee is None:
            raise EmployeeNotFoundException(eid)
        return employee

    def add_employee(self, payload: EmployeeCreate) -> Employee:
        if self.repository.get_by_id(payload.eid) is not None:
            raise EmployeeAlreadyExistsException(payload.eid)
        return self.repository.add(Employee(**payload.model_dump()))

    def update_employee(self, eid: int, payload: EmployeeUpdate) -> Employee:
        employee = self.get_employee_by_id(eid)
        return self.repository.update(employee, payload.model_dump(exclude_none=True))

    def delete_employee_by_id(self, eid: int) -> None:
        employee = self.get_employee_by_id(eid)
        self.repository.delete(employee)

    def delete_all_employees(self) -> int:
        return self.repository.delete_all()
