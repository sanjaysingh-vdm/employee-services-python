"""
Python script to seed employee data into the database
Run this script to insert sample employee records
"""

from sqlalchemy.orm import Session
from app.core.database import SessionLocal, engine
from app.models.employee import Employee, Base

def seed_employees():
    """Insert sample employee data"""
    # Create tables if they don't exist
    Base.metadata.create_all(bind=engine)
    
    db: Session = SessionLocal()
    
    try:
        # Check if employees already exist
        existing = db.query(Employee).count()
        if existing > 0:
            print(f"Database already contains {existing} employees. Skipping seed.")
            return
        
        # Sample employee data
        employees = [
            Employee(name="John Doe", position="Software Engineer", salary=80000),
            Employee(name="Jane Smith", position="Senior Developer", salary=95000),
            Employee(name="Mike Johnson", position="Product Manager", salary=75000),
            Employee(name="Sarah Williams", position="HR Manager", salary=70000),
            Employee(name="Robert Brown", position="DevOps Engineer", salary=85000),
            Employee(name="Emily Davis", position="UI/UX Designer", salary=72000),
        ]
        
        # Insert data
        db.add_all(employees)
        db.commit()
        
        print(f"✓ Successfully inserted {len(employees)} employee records!")
        
        # Display inserted records
        all_employees = db.query(Employee).all()
        print("\nInserted Employees:")
        print("-" * 60)
        for emp in all_employees:
            print(f"ID: {emp.id} | Name: {emp.name} | Position: {emp.position} | Salary: ${emp.salary}")
        
    except Exception as e:
        db.rollback()
        print(f"Error inserting data: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_employees()
