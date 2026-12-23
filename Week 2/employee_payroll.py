CREATE TABLE departments (
    department_id SERIAL PRIMARY KEY,
    department_name VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE employees (
    employee_id SERIAL PRIMARY KEY,
    employee_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    department_id INT REFERENCES departments(department_id),
    salary NUMERIC(10,2) CHECK (salary > 0)
);

CREATE TABLE payroll (
    payroll_id SERIAL PRIMARY KEY,
    employee_id INT REFERENCES employees(employee_id),
    payment_month VARCHAR(20) NOT NULL,
    amount NUMERIC(10,2) CHECK (amount > 0),
    UNIQUE(employee_id, payment_month)
);

INSERT INTO departments (department_name)
VALUES
('Development'),
('Data Science'),
('Human Resources');

INSERT INTO employees
(employee_name, email, department_id, salary)
VALUES
('Arun', 'arun@gmail.com', 1, 40000),
('Priya', 'priya@gmail.com', 2, 50000),
('Ravi', 'ravi@gmail.com', 1, 35000);

INSERT INTO payroll
(employee_id, payment_month, amount)
VALUES
(1, 'December 2026', 40000),
(2, 'December 2026', 50000),
(3, 'December 2026', 35000);

SELECT * FROM employees;

SELECT * FROM payroll;

BEGIN;

UPDATE employees
SET salary = 45000
WHERE employee_id = 1;

UPDATE payroll
SET amount = 45000
WHERE employee_id = 1
AND payment_month = 'December 2026';

COMMIT;

BEGIN;

UPDATE employees
SET salary = 60000
WHERE employee_id = 2;

ROLLBACK;

CREATE INDEX idx_employee_name
ON employees(employee_name);

EXPLAIN
SELECT *
FROM employees
WHERE employee_name = 'Arun';

SELECT * FROM employees;
SELECT * FROM payroll;
