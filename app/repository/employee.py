from sqlalchemy.orm import Session
from app.models.employee import Employee
from app.schemas.employee import EmployeeCreate, EmployeeUpdate

class EmployeeRepository:
    
    @staticmethod
    def create_employee(db: Session, employee: EmployeeCreate) -> Employee:
        """Create a new employee"""
        db_employee = Employee(
            name=employee.name,
            position=employee.position,
            salary=employee.salary
        )
        db.add(db_employee)
        db.commit()
        db.refresh(db_employee)
        return db_employee
    
    @staticmethod
    def get_employee(db: Session, employee_id: int) -> Employee:
        """Get employee by ID"""
        return db.query(Employee).filter(Employee.id == employee_id).first()
    
    @staticmethod
    def get_all_employees(db: Session, skip: int = 0, limit: int = 10) -> list:
        """Get all employees with pagination"""
        return db.query(Employee).offset(skip).limit(limit).all()
    
    @staticmethod
    def update_employee(db: Session, employee_id: int, employee: EmployeeUpdate) -> Employee:
        """Update an employee"""
        db_employee = db.query(Employee).filter(Employee.id == employee_id).first()
        if db_employee:
            update_data = employee.dict(exclude_unset=True)
            for key, value in update_data.items():
                setattr(db_employee, key, value)
            db.commit()
            db.refresh(db_employee)
        return db_employee
    
    @staticmethod
    def delete_employee(db: Session, employee_id: int) -> bool:
        """Delete an employee"""
        db_employee = db.query(Employee).filter(Employee.id == employee_id).first()
        if db_employee:
            db.delete(db_employee)
            db.commit()
            return True
        return False
