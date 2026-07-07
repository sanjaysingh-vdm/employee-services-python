"""
Python script to create employee table using SQLAlchemy models
Run this script to automatically create all database tables
"""

from app.core.database import engine
from app.models.employee import Base

def create_tables():
    """Create all database tables defined in models"""
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✓ Tables created successfully!")

if __name__ == "__main__":
    create_tables()
