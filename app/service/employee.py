from sqlalchemy.orm import Session
from app.repository.employee import EmployeeRepository
from app.schemas.employee import EmployeeCreate, EmployeeUpdate, EmployeeResponse

class EmployeeService:
    
    @staticmethod
    def create_employee(db: Session, employee: EmployeeCreate) -> EmployeeResponse:
        """Service to create employee"""
        return EmployeeRepository.create_employee(db, employee)
    
    @staticmethod
    def get_employee(db: Session, employee_id: int) -> EmployeeResponse:
        """Service to get employee by ID"""
        return EmployeeRepository.get_employee(db, employee_id)
    
    @staticmethod
    def get_all_employees(db: Session, skip: int = 0, limit: int = 10) -> list:
        """Service to get all employees"""
        return EmployeeRepository.get_all_employees(db, skip, limit)
    
    @staticmethod
    def update_employee(db: Session, employee_id: int, employee: EmployeeUpdate) -> EmployeeResponse:
        """Service to update employee"""
        return EmployeeRepository.update_employee(db, employee_id, employee)
    
    @staticmethod
    def delete_employee(db: Session, employee_id: int) -> bool:
        """Service to delete employee"""
        return EmployeeRepository.delete_employee(db, employee_id)
