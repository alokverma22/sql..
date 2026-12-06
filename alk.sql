CREATE DATABASE IF NOT EXISTS company_db;
USE company_db;

CREATE TABLE departments (
    dept_id INT PRIMARY KEY,
    dept_name VARCHAR(50)
);

CREATE TABLE employees (
    emp_id INT PRIMARY KEY,
    emp_name VARCHAR(50),
    salary INT,
    dept_id INT,
    FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
);

INSERT INTO departments VALUES 
(1, 'IT'), 
(2, 'HR'), 
(3, 'Sales');

INSERT INTO employees VALUES 
(101, 'Aarav', 60000, 1),
(102, 'ESHA', 34555, 2),
(103, 'Rohan', 55000, 1),
(104, 'Ananya', 50000, 3);
