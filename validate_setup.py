"""
Validation script to verify all database configurations and dependencies
Run this before running the API to ensure everything is set up correctly
"""

import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check Python version"""
    version = sys.version_info
    print(f"✓ Python version: {version.major}.{version.minor}.{version.micro}")
    return True

def check_dependencies():
    """Check if all required packages are installed"""
    required_packages = [
        "fastapi",
        "uvicorn",
        "sqlalchemy",
        "pydantic",
        "pymysql",
        "mysql",
        "dotenv"
    ]
    
    print("\nChecking dependencies...")
    missing = []
    
    for package in required_packages:
        try:
            __import__(package if package != "mysql" else "mysql.connector")
            print(f"  ✓ {package}")
        except ImportError:
            print(f"  ✗ {package} - MISSING")
            missing.append(package)
    
    if missing:
        print(f"\nMissing packages: {', '.join(missing)}")
        print("Run: pip install -r requirements.txt")
        return False
    return True

def check_mysql_connection():
    """Check MySQL connection"""
    print("\nChecking MySQL connection...")
    try:
        import mysql.connector
        from app.core.config import DATABASE_CONFIG
        
        config = DATABASE_CONFIG
        connection = mysql.connector.connect(
            host=config["host"],
            user=config["user"],
            password=config["password"]
        )
        
        cursor = connection.cursor()
        cursor.execute("SELECT 1")
        result = cursor.fetchone()
        cursor.close()
        connection.close()
        
        print(f"  ✓ MySQL Server: {config['host']}:{config['port']}")
        print(f"  ✓ User: {config['user']}")
        return True
        
    except Exception as e:
        print(f"  ✗ MySQL connection failed: {e}")
        print("\n  Troubleshooting:")
        print("    - Is MySQL running?")
        print("    - Check credentials in .env file")
        print("    - Run: python setup_database.py")
        return False

def check_database():
    """Check if database and tables exist"""
    print("\nChecking database and tables...")
    try:
        import mysql.connector
        from app.core.config import DATABASE_CONFIG
        
        config = DATABASE_CONFIG
        connection = mysql.connector.connect(
            host=config["host"],
            user=config["user"],
            password=config["password"],
            database=config["database"]
        )
        
        cursor = connection.cursor()
        
        # Check employees table
        cursor.execute("""
            SELECT COUNT(*) FROM information_schema.TABLES 
            WHERE TABLE_SCHEMA = %s AND TABLE_NAME = 'employees'
        """, (config["database"],))
        
        result = cursor.fetchone()
        if result[0] > 0:
            print(f"  ✓ Database: {config['database']}")
            print(f"  ✓ Table: employees")
        else:
            print(f"  ✗ Table 'employees' not found")
            print("    Run: python setup_database.py")
            cursor.close()
            connection.close()
            return False
        
        # Get row count
        cursor.execute("SELECT COUNT(*) FROM employees")
        count = cursor.fetchone()[0]
        print(f"  ✓ Rows in employees: {count}")
        
        cursor.close()
        connection.close()
        return True
        
    except Exception as e:
        print(f"  ✗ Database check failed: {e}")
        return False

def check_env_file():
    """Check if .env file exists and is configured"""
    print("\nChecking configuration files...")
    env_path = Path(".env")
    
    if env_path.exists():
        print(f"  ✓ .env file found")
        return True
    else:
        print(f"  ✗ .env file not found")
        print("    Creating default .env...")
        with open(".env", "w") as f:
            f.write("DB_HOST=localhost\n")
            f.write("DB_PORT=3306\n")
            f.write("DB_USER=root\n")
            f.write("DB_PASSWORD=7827255655\n")
            f.write("DB_NAME=manageHospital\n")
        print("  ✓ .env file created")
        return True

def main():
    """Run all checks"""
    print("=" * 60)
    print("Employee Management API - Configuration Validator")
    print("=" * 60)
    
    checks = [
        ("Python Version", check_python_version),
        ("Configuration Files", check_env_file),
        ("Dependencies", check_dependencies),
        ("MySQL Connection", check_mysql_connection),
        ("Database & Tables", check_database),
    ]
    
    results = []
    for name, check_func in checks:
        try:
            result = check_func()
            results.append((name, result))
        except Exception as e:
            print(f"\n✗ Error during {name} check: {e}")
            results.append((name, False))
    
    print("\n" + "=" * 60)
    print("Summary:")
    print("=" * 60)
    
    all_passed = True
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {name}")
        if not result:
            all_passed = False
    
    print("=" * 60)
    
    if all_passed:
        print("\n✓ All checks passed! Ready to run:")
        print("  python -m app.main")
    else:
        print("\n✗ Some checks failed. Please fix the issues above.")
        print("  Common fixes:")
        print("    1. pip install -r requirements.txt")
        print("    2. python setup_database.py")
        print("    3. Check .env file configuration")
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
