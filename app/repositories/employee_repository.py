from typing import Optional

from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.models.employee import Employee


class EmployeeRepository:
    """Data-access layer: only talks to the database."""

    def __init__(self, db: Session):
        self.db = db

    def get_all(self) -> list[Employee]:
        return list(self.db.scalars(select(Employee).order_by(Employee.eid)))

    def get_by_id(self, eid: int) -> Optional[Employee]:
        return self.db.get(Employee, eid)

    def add(self, employee: Employee) -> Employee:
        self.db.add(employee)
        self.db.commit()
        self.db.refresh(employee)
        return employee

    def update(self, employee: Employee, data: dict) -> Employee:
        for key, value in data.items():
            setattr(employee, key, value)
        self.db.commit()
        self.db.refresh(employee)
        return employee

    def delete(self, employee: Employee) -> None:
        self.db.delete(employee)
        self.db.commit()

    def delete_all(self) -> int:
        result = self.db.execute(delete(Employee))
        self.db.commit()
        return result.rowcount
