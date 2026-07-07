-- MySQL Employee Table Creation Script
-- Database: manageHospital
-- This script creates the employees table with appropriate columns and constraints

CREATE TABLE IF NOT EXISTS employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    position VARCHAR(255) NOT NULL,
    salary FLOAT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_name (name),
    CONSTRAINT chk_salary CHECK (salary >= 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Insert sample employee data (optional)
INSERT INTO employees (name, position, salary) VALUES
('John Doe', 'Software Engineer', 80000),
('Jane Smith', 'Senior Developer', 95000),
('Mike Johnson', 'Product Manager', 75000),
('Sarah Williams', 'HR Manager', 70000);

-- Display the created table structure
DESCRIBE employees;

-- Display inserted records
SELECT * FROM employees;
