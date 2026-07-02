-- ============================================================
-- HR Analytics Dashboard — Database Schema
-- Engine: MySQL 8.0+
-- ============================================================

CREATE DATABASE IF NOT EXISTS hr_analytics
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE hr_analytics;

-- ── Main Employee Table ───────────────────────────────────────
DROP TABLE IF EXISTS employees;

CREATE TABLE employees (
    id                      INT AUTO_INCREMENT PRIMARY KEY,
    employee_id             INT             NOT NULL UNIQUE,
    employee_name           VARCHAR(100)    NOT NULL,
    age                     TINYINT UNSIGNED NOT NULL,
    gender                  ENUM('Male','Female') NOT NULL,
    marital_status          ENUM('Single','Married','Divorced') NOT NULL,
    city                    VARCHAR(50)     NOT NULL,

    -- Job Info
    department              VARCHAR(60)     NOT NULL,
    job_role                VARCHAR(80)     NOT NULL,
    job_level               TINYINT UNSIGNED,
    business_travel         VARCHAR(40),
    overtime                ENUM('Yes','No') NOT NULL DEFAULT 'No',

    -- Education
    education_field         VARCHAR(50),
    education_level         TINYINT UNSIGNED,
    education_label         VARCHAR(30),

    -- Compensation & Experience
    monthly_salary          DECIMAL(10,2)   NOT NULL,
    daily_rate              DECIMAL(10,2),
    hourly_rate             DECIMAL(10,2),
    percent_salary_hike     TINYINT UNSIGNED,
    stock_option_level      TINYINT UNSIGNED,
    experience_years        TINYINT UNSIGNED,
    years_at_company        TINYINT UNSIGNED,
    years_in_current_role   TINYINT UNSIGNED,
    years_since_promotion   TINYINT UNSIGNED,
    years_with_manager      TINYINT UNSIGNED,
    num_companies_worked    TINYINT UNSIGNED,

    -- Performance & Satisfaction
    job_satisfaction        TINYINT UNSIGNED,
    satisfaction_label      VARCHAR(20),
    performance_rating      TINYINT UNSIGNED,
    performance_label       VARCHAR(20),
    environment_satisfaction TINYINT UNSIGNED,
    relationship_satisfaction TINYINT UNSIGNED,
    job_involvement         TINYINT UNSIGNED,
    work_life_balance       TINYINT UNSIGNED,
    wlb_label               VARCHAR(10),
    training_times          TINYINT UNSIGNED,

    -- Attrition
    attrition               ENUM('Yes','No') NOT NULL DEFAULT 'No',
    attrition_flag          TINYINT UNSIGNED NOT NULL DEFAULT 0,
    employee_status         ENUM('Active','Attrited') NOT NULL,

    -- Derived
    age_group               VARCHAR(15),
    experience_group        VARCHAR(15),
    salary_band             VARCHAR(10),
    joining_date            DATE,
    dept_attrition_rate     DECIMAL(5,4),

    -- Metadata
    created_at              TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at              TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,

    INDEX idx_department    (department),
    INDEX idx_attrition     (attrition),
    INDEX idx_gender        (gender),
    INDEX idx_job_role      (job_role),
    INDEX idx_joining_date  (joining_date),
    INDEX idx_salary        (monthly_salary)
) ENGINE=InnoDB;

-- ── Load data from CSV (adjust path as needed) ────────────────
-- LOAD DATA LOCAL INFILE '/path/to/employee_clean.csv'
-- INTO TABLE employees
-- FIELDS TERMINATED BY ',' ENCLOSED BY '"'
-- LINES TERMINATED BY '\n'
-- IGNORE 1 ROWS
-- (employee_id, age, attrition, business_travel, daily_rate, department,
--  distance_from_home, education_level, education_field, ...);

-- ── Lookup/Reference Tables ───────────────────────────────────
CREATE TABLE IF NOT EXISTS department_ref (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    dept_name   VARCHAR(60) UNIQUE NOT NULL,
    dept_code   VARCHAR(5)
);

INSERT IGNORE INTO department_ref (dept_name, dept_code) VALUES
    ('Sales',                  'SALE'),
    ('Research & Development', 'R&D'),
    ('Human Resources',        'HR');

CREATE TABLE IF NOT EXISTS education_ref (
    level       TINYINT PRIMARY KEY,
    label       VARCHAR(30) NOT NULL
);

INSERT IGNORE INTO education_ref VALUES
    (1,'Below College'),(2,'College'),(3,'Bachelor'),(4,'Master'),(5,'Doctor');

CREATE TABLE IF NOT EXISTS performance_ref (
    rating  TINYINT PRIMARY KEY,
    label   VARCHAR(20) NOT NULL
);

INSERT IGNORE INTO performance_ref VALUES
    (1,'Low'),(2,'Good'),(3,'Excellent'),(4,'Outstanding');
