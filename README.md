# Employee Management API - CRUD Operations

A FastAPI-based REST API for managing employee records with full CRUD operations.

## Features
- **Create** - Add new employees
- **Read** - Retrieve employee(s) by ID or all employees
- **Update** - Modify employee details
- **Delete** - Remove employees
- SQLite database integration
- Automatic API documentation (Swagger UI)

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the API

```bash
python -m app.main
```

The API will be available at `http://localhost:8000`

## API Endpoints

### Create Employee (POST)
```
POST /api/employees/
Content-Type: application/json

{
    "name": "John Doe",
    "position": "Software Engineer",
    "salary": 80000
}
```

### Get All Employees (GET)
```
GET /api/employees/?skip=0&limit=10
```

### Get Employee by ID (GET)
```
GET /api/employees/{employee_id}
```

### Update Employee (PUT)
```
PUT /api/employees/{employee_id}
Content-Type: application/json

{
    "name": "Jane Doe",
    "position": "Senior Engineer",
    "salary": 95000
}
```

### Delete Employee (DELETE)
```
DELETE /api/employees/{employee_id}
```

### Health Check (GET)
```
GET /health
```

## Project Structure

```
app/
├── api/               # API route endpoints
│   └── employee.py    # Employee API routes
├── core/              # Core configurations
│   └── database.py    # Database setup and connection
├── models/            # SQLAlchemy models
│   └── employee.py    # Employee database model
├── repository/        # Data access layer
│   └── employee.py    # Employee repository (CRUD operations)
├── schemas/           # Pydantic models
│   └── employee.py    # Employee request/response schemas
├── service/           # Business logic layer
│   └── employee.py    # Employee service logic
└── main.py            # FastAPI app initialization
```

## Interactive API Documentation

Visit `http://localhost:8000/docs` to access Swagger UI for interactive testing
Visit `http://localhost:8000/redoc` for ReDoc documentation

## Architecture

- **Models**: SQLAlchemy ORM models for database tables
- **Schemas**: Pydantic models for request/response validation
- **Repository**: Data access layer (SQL queries)
- **Service**: Business logic layer (validation, processing)
- **API**: FastAPI route handlers

This follows the Layered Architecture pattern for better code organization and maintainability.
