CREATE DATABASE IF NOT EXISTS jars_portal;
USE jars_portal;

CREATE TABLE IF NOT EXISTS portal_admins (
    id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    name VARCHAR(100) NOT NULL,
    access_level ENUM('super_admin', 'hr', 'it') DEFAULT 'hr',
    is_active TINYINT(1) DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    given_name VARCHAR(100),
    surname VARCHAR(100),
    user_principal_name VARCHAR(255) UNIQUE,
    personal_email VARCHAR(255),
    personal_phone VARCHAR(50),
    is_active TINYINT(1) DEFAULT 1,
    has_fa_card TINYINT(1) DEFAULT 0,
    fa_card_date DATE
);

CREATE TABLE locations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    state VARCHAR(100) NOT NULL
);

CREATE TABLE departments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL
);

CREATE TABLE roles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    role_name VARCHAR(255) NOT NULL,
    department VARCHAR(255),
    department_id INT,
    state VARCHAR(100),
    FOREIGN KEY (department_id) REFERENCES departments(id)
);

CREATE TABLE employment_details (
    id INT AUTO_INCREMENT PRIMARY KEY,
    employee_id INT,
    state VARCHAR(100),
    office VARCHAR(255),
    department VARCHAR(255),
    job_title VARCHAR(255),
    start_date DATE,
    role_id INT,
    FOREIGN KEY (employee_id) REFERENCES employees(id),
    FOREIGN KEY (role_id) REFERENCES roles(id)
);

CREATE TABLE platforms (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    description TEXT
);

CREATE TABLE role_platform_mapping (
    id INT AUTO_INCREMENT PRIMARY KEY,
    role_id INT,
    platform_id INT,
    provisioning_action ENUM('automatic', 'manual') DEFAULT 'automatic',
    FOREIGN KEY (role_id) REFERENCES roles(id),
    FOREIGN KEY (platform_id) REFERENCES platforms(id)
);

CREATE TABLE form_submissions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    employee_id INT,
    action_type VARCHAR(50),
    requester_name VARCHAR(255),
    requester_upn VARCHAR(255),
    raw_payload JSON,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (employee_id) REFERENCES employees(id)
);

CREATE TABLE task_templates (
    id INT AUTO_INCREMENT PRIMARY KEY,
    action_type VARCHAR(50) NOT NULL,
    task_name VARCHAR(255) NOT NULL,
    task_description TEXT,
    condition_state VARCHAR(100),
    condition_department_id INT,
    condition_role_id INT,
    condition_platform_id INT,
    clickup_list_id VARCHAR(100),
    FOREIGN KEY (condition_department_id) REFERENCES departments(id),
    FOREIGN KEY (condition_role_id) REFERENCES roles(id),
    FOREIGN KEY (condition_platform_id) REFERENCES platforms(id)
);