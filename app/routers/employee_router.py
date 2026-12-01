from fastapi import APIRouter, Depends, Path, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.repositories.employee_repository import EmployeeRepository
from app.schemas.employee import EmployeeCreate, EmployeeResponse, EmployeeUpdate, MessageResponse
from app.services.employee_service import EmployeeService

router = APIRouter(prefix="/employees", tags=["Employees"])


def get_service(db: Session = Depends(get_db)) -> EmployeeService:
    return EmployeeService(EmployeeRepository(db))


EidPath = Path(..., gt=0, description="Employee ID")


@router.get("", response_model=list[EmployeeResponse], summary="getallemp")
def get_all_employees(service: EmployeeService = Depends(get_service)):
    return service.get_all_employees()


@router.post("", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED, summary="addemp")
def add_employee(payload: EmployeeCreate, service: EmployeeService = Depends(get_service)):
    return service.add_employee(payload)


@router.get("/{eid}", response_model=EmployeeResponse, summary="getempid")
def get_employee_by_id(eid: int = EidPath, service: EmployeeService = Depends(get_service)):
    return service.get_employee_by_id(eid)


@router.put("/{eid}", response_model=EmployeeResponse, summary="updateemp")
def update_employee(
    payload: EmployeeUpdate, eid: int = EidPath, service: EmployeeService = Depends(get_service)
):
    return service.update_employee(eid, payload)


@router.delete("", response_model=MessageResponse, summary="deleteall")
def delete_all_employees(service: EmployeeService = Depends(get_service)):
    count = service.delete_all_employees()
    return MessageResponse(message=f"Deleted {count} employee(s)")


@router.delete("/{eid}", response_model=MessageResponse, summary="deletebyid")
def delete_employee_by_id(eid: int = EidPath, service: EmployeeService = Depends(get_service)):
    service.delete_employee_by_id(eid)
    return MessageResponse(message=f"Employee with eid {eid} deleted")
