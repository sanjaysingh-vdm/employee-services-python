# Database Configuration - Troubleshooting & Setup Guide

## Issues Fixed

### 1. ✓ Database Connection String
- **Before**: Basic connection without proper charset
- **After**: Enhanced with UTF-8 charset support (`charset=utf8mb4`)

### 2. ✓ Connection Pooling
- Added connection pooling for better performance
- Configured pool size and max overflow
- Added connection health checks (`pool_pre_ping=True`)

### 3. ✓ Error Handling
- Added try-catch blocks for connection failures
- Detailed error messages for troubleshooting
- Session error handling and rollback support

### 4. ✓ Configuration Management
- Created `.env` file for environment variables
- Config module for centralized settings
- Easy credential management

### 5. ✓ Database Setup
- Created automated setup script: `setup_database.py`
- Validates MySQL connection
- Creates database and tables automatically

### 6. ✓ Dependencies
- Added `python-dotenv` for environment variables
- Added `mysql-connector-python` for better MySQL support
- All dependencies in `requirements.txt`

---

## Complete Setup Instructions

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Verify MySQL Configuration
Edit `.env` file if needed:
```
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=7827255655
DB_NAME=manageHospital
```

### Step 3: Setup Database
```bash
python setup_database.py
```

This will:
- ✓ Create database `manageHospital`
- ✓ Create `employees` table
- ✓ Validate MySQL connection

### Step 4: Seed Sample Data (Optional)
```bash
python seed_employees.py
```

### Step 5: Run the API
```bash
python -m app.main
```

---

## Database Connection Details

### MySQL Configuration Parameters:
- **Host**: localhost
- **Port**: 3306
- **Username**: root
- **Password**: 7827255655
- **Database**: manageHospital
- **Charset**: utf8mb4
- **Connection Pool**: 5 (main) + 10 (overflow)
- **Recycle Pool**: 3600 seconds

---

## Troubleshooting

### Issue: "Connection refused"
**Solution:**
- Ensure MySQL is running: `services.msc` (Windows)
- Check if MySQL is on port 3306
- Verify firewall settings

### Issue: "Unknown database 'manageHospital'"
**Solution:**
```bash
python setup_database.py
```

### Issue: "Access denied for user 'root'"
**Solution:**
- Update `.env` file with correct credentials
- Verify MySQL root password: `mysql -u root -p`

### Issue: "Column name is invalid"
**Solution:**
- Delete and recreate: `python setup_database.py`
- Check database encoding: `SHOW CREATE TABLE employees;`

---

## Files Reference

| File | Purpose |
|------|---------|
| `.env` | Environment variables |
| `app/core/config.py` | Configuration module |
| `app/core/database.py` | Database connection & session |
| `setup_database.py` | Database initialization |
| `seed_employees.py` | Sample data insertion |
| `requirements.txt` | Python dependencies |

---

## API Endpoints

All endpoints are prefixed with `/api/employees`

```
POST   /api/employees/           - Create employee
GET    /api/employees/           - List employees
GET    /api/employees/{id}       - Get employee by ID
PUT    /api/employees/{id}       - Update employee
DELETE /api/employees/{id}       - Delete employee
GET    /health                   - Health check
GET    /                         - Welcome message
```

---

## Documentation

Interactive API docs available at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

---

## Database Schema

```sql
CREATE TABLE employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    position VARCHAR(255) NOT NULL,
    salary FLOAT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_name (name),
    CONSTRAINT chk_salary CHECK (salary >= 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
```

---

## Quick Test Commands

```bash
# Create employee
curl -X POST http://localhost:8000/api/employees/ \
  -H "Content-Type: application/json" \
  -d '{"name":"John Doe","position":"Engineer","salary":80000}'

# Get all employees
curl http://localhost:8000/api/employees/

# Get employee by ID
curl http://localhost:8000/api/employees/1

# Update employee
curl -X PUT http://localhost:8000/api/employees/1 \
  -H "Content-Type: application/json" \
  -d '{"salary":85000}'

# Delete employee
curl -X DELETE http://localhost:8000/api/employees/1

# Health check
curl http://localhost:8000/health
```

---

## Support

For issues or questions, check:
1. MySQL server is running
2. Credentials in `.env` are correct
3. Run `python setup_database.py` to reset
4. Check API logs for detailed errors
