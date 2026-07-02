-- ============================================================
-- HR Analytics Dashboard — Analysis Queries
-- Engine: MySQL 8.0+
-- ============================================================
USE hr_analytics;

-- ════════════════════════════════════════════════════════════
-- SECTION 1 — KPI METRICS
-- ════════════════════════════════════════════════════════════

-- Q1: Core KPIs in a single query
SELECT
    COUNT(*)                                            AS total_employees,
    SUM(CASE WHEN attrition='No'  THEN 1 ELSE 0 END)  AS active_employees,
    SUM(attrition_flag)                                 AS attrition_count,
    ROUND(AVG(attrition_flag) * 100, 2)                AS attrition_rate_pct,
    ROUND(AVG(monthly_salary), 2)                       AS avg_monthly_salary,
    ROUND(AVG(experience_years), 1)                     AS avg_experience_years,
    ROUND(AVG(job_satisfaction), 2)                     AS avg_job_satisfaction,
    ROUND(AVG(performance_rating), 2)                   AS avg_performance_rating,
    ROUND(AVG(age), 1)                                  AS avg_age
FROM employees;

-- Q2: Attrition Rate by Department
SELECT
    department,
    COUNT(*)                                    AS total,
    SUM(attrition_flag)                          AS attrited,
    ROUND(AVG(attrition_flag) * 100, 2)         AS attrition_pct,
    ROUND(AVG(monthly_salary), 2)               AS avg_salary
FROM employees
GROUP BY department
ORDER BY attrition_pct DESC;

-- ════════════════════════════════════════════════════════════
-- SECTION 2 — DEPARTMENT ANALYSIS
-- ════════════════════════════════════════════════════════════

-- Q3: Full Department Breakdown
SELECT
    e.department,
    COUNT(*)                                                AS headcount,
    SUM(e.attrition_flag)                                   AS attrition_count,
    ROUND(SUM(e.attrition_flag) / COUNT(*) * 100, 2)        AS attrition_rate,
    ROUND(AVG(e.monthly_salary), 0)                         AS avg_salary,
    ROUND(AVG(e.job_satisfaction), 2)                       AS avg_satisfaction,
    ROUND(AVG(e.performance_rating), 2)                     AS avg_performance,
    ROUND(AVG(e.experience_years), 1)                       AS avg_experience,
    RANK() OVER (ORDER BY AVG(e.performance_rating) DESC)   AS perf_rank,
    RANK() OVER (ORDER BY AVG(e.monthly_salary) DESC)       AS salary_rank
FROM employees e
GROUP BY e.department;

-- Q4: Job Role Analysis with Window Functions
SELECT
    job_role,
    department,
    COUNT(*)                                               AS headcount,
    ROUND(AVG(monthly_salary), 0)                          AS avg_salary,
    ROUND(AVG(job_satisfaction), 2)                        AS avg_satisfaction,
    SUM(attrition_flag)                                    AS attrition_count,
    ROUND(AVG(attrition_flag) * 100, 2)                    AS attrition_pct,
    RANK() OVER (PARTITION BY department
                 ORDER BY AVG(monthly_salary) DESC)        AS salary_rank_in_dept,
    DENSE_RANK() OVER (ORDER BY COUNT(*) DESC)             AS headcount_rank
FROM employees
GROUP BY job_role, department
ORDER BY department, avg_salary DESC;

-- ════════════════════════════════════════════════════════════
-- SECTION 3 — GENDER ANALYSIS
-- ════════════════════════════════════════════════════════════

-- Q5: Gender Distribution & Attrition
SELECT
    gender,
    COUNT(*)                                    AS total,
    ROUND(COUNT(*) / SUM(COUNT(*)) OVER() * 100, 2) AS pct_of_total,
    SUM(attrition_flag)                          AS attrited,
    ROUND(AVG(attrition_flag) * 100, 2)         AS attrition_rate,
    ROUND(AVG(monthly_salary), 0)               AS avg_salary,
    ROUND(AVG(job_satisfaction), 2)             AS avg_satisfaction
FROM employees
GROUP BY gender;

-- Q6: Gender by Department
SELECT
    department,
    gender,
    COUNT(*) AS count,
    ROUND(AVG(monthly_salary), 0) AS avg_salary
FROM employees
GROUP BY department, gender
ORDER BY department, gender;

-- ════════════════════════════════════════════════════════════
-- SECTION 4 — SALARY & COMPENSATION ANALYSIS
-- ════════════════════════════════════════════════════════════

-- Q7: Salary Distribution by Band
SELECT
    salary_band,
    COUNT(*)                            AS headcount,
    ROUND(AVG(monthly_salary), 0)       AS avg_salary,
    SUM(attrition_flag)                  AS attrition_count,
    ROUND(AVG(attrition_flag)*100, 2)   AS attrition_rate
FROM employees
WHERE salary_band IS NOT NULL
GROUP BY salary_band
ORDER BY MIN(monthly_salary);

-- Q8: Salary Percentiles by Department
SELECT
    department,
    ROUND(MIN(monthly_salary), 0)                               AS min_salary,
    ROUND(AVG(monthly_salary), 0)                               AS avg_salary,
    ROUND(MAX(monthly_salary), 0)                               AS max_salary,
    ROUND(PERCENTILE_CONT(0.25) WITHIN GROUP
          (ORDER BY monthly_salary) OVER (PARTITION BY department), 0) AS p25,
    ROUND(PERCENTILE_CONT(0.50) WITHIN GROUP
          (ORDER BY monthly_salary) OVER (PARTITION BY department), 0) AS median_salary,
    ROUND(PERCENTILE_CONT(0.75) WITHIN GROUP
          (ORDER BY monthly_salary) OVER (PARTITION BY department), 0) AS p75
FROM employees
GROUP BY department, monthly_salary;
-- Note: PERCENTILE_CONT is MySQL 8.0.31+; if unavailable, use subquery approach.

-- Q9: Salary vs Performance Correlation
SELECT
    performance_label,
    performance_rating,
    COUNT(*)                            AS headcount,
    ROUND(AVG(monthly_salary), 0)       AS avg_salary,
    ROUND(AVG(percent_salary_hike), 1)  AS avg_hike_pct,
    ROUND(AVG(job_satisfaction), 2)     AS avg_satisfaction
FROM employees
GROUP BY performance_label, performance_rating
ORDER BY performance_rating;

-- ════════════════════════════════════════════════════════════
-- SECTION 5 — ATTRITION DEEP DIVE
-- ════════════════════════════════════════════════════════════

-- Q10: Attrition by Age Group
SELECT
    age_group,
    COUNT(*)                            AS total,
    SUM(attrition_flag)                  AS attrited,
    ROUND(AVG(attrition_flag)*100, 2)   AS attrition_pct
FROM employees
WHERE age_group IS NOT NULL
GROUP BY age_group
ORDER BY MIN(age);

-- Q11: Attrition by Overtime
SELECT
    overtime,
    COUNT(*)                            AS total,
    SUM(attrition_flag)                  AS attrited,
    ROUND(AVG(attrition_flag)*100, 2)   AS attrition_pct,
    ROUND(AVG(monthly_salary), 0)       AS avg_salary
FROM employees
GROUP BY overtime;

-- Q12: Attrition by Work-Life Balance
SELECT
    wlb_label,
    work_life_balance,
    COUNT(*)                            AS total,
    ROUND(AVG(attrition_flag)*100, 2)   AS attrition_pct
FROM employees
GROUP BY wlb_label, work_life_balance
ORDER BY work_life_balance;

-- Q13: Attrition by Marital Status
SELECT
    marital_status,
    COUNT(*)                            AS total,
    SUM(attrition_flag)                  AS attrited,
    ROUND(AVG(attrition_flag)*100, 2)   AS attrition_pct,
    ROUND(AVG(monthly_salary), 0)       AS avg_salary
FROM employees
GROUP BY marital_status
ORDER BY attrition_pct DESC;

-- ════════════════════════════════════════════════════════════
-- SECTION 6 — JOINING TRENDS
-- ════════════════════════════════════════════════════════════

-- Q14: Monthly Joining Trend (last 5 years)
SELECT
    DATE_FORMAT(joining_date, '%Y-%m')  AS month_year,
    COUNT(*)                            AS new_hires,
    SUM(attrition_flag)                  AS attrited,
    SUM(SUM(COUNT(*))) OVER
        (ORDER BY DATE_FORMAT(joining_date,'%Y-%m'))
                                        AS cumulative_headcount
FROM employees
WHERE joining_date >= DATE_SUB(CURDATE(), INTERVAL 5 YEAR)
GROUP BY month_year
ORDER BY month_year;

-- Q15: Yearly Attrition Trend
SELECT
    YEAR(joining_date)              AS join_year,
    COUNT(*)                        AS total_hired,
    SUM(attrition_flag)              AS attrited,
    ROUND(AVG(attrition_flag)*100,2) AS attrition_pct
FROM employees
GROUP BY join_year
ORDER BY join_year;

-- ════════════════════════════════════════════════════════════
-- SECTION 7 — CTE & ADVANCED QUERIES
-- ════════════════════════════════════════════════════════════

-- Q16: High-Risk Employees (CTE)
WITH high_risk AS (
    SELECT
        employee_id, employee_name, department, job_role,
        monthly_salary, job_satisfaction, work_life_balance,
        overtime, attrition,
        (CASE WHEN overtime='Yes'           THEN 2 ELSE 0 END +
         CASE WHEN job_satisfaction <= 2    THEN 2 ELSE 0 END +
         CASE WHEN work_life_balance <= 2   THEN 2 ELSE 0 END +
         CASE WHEN years_since_promotion>=3 THEN 1 ELSE 0 END +
         CASE WHEN num_companies_worked>=5  THEN 1 ELSE 0 END
        )                                               AS risk_score
    FROM employees
),
ranked AS (
    SELECT *, DENSE_RANK() OVER (ORDER BY risk_score DESC) AS risk_rank
    FROM high_risk
)
SELECT * FROM ranked WHERE risk_rank <= 20 ORDER BY risk_score DESC;

-- Q17: Department Performance Summary (CTE)
WITH dept_stats AS (
    SELECT
        department,
        COUNT(*)                        AS headcount,
        ROUND(AVG(monthly_salary),0)    AS avg_salary,
        ROUND(AVG(performance_rating),2) AS avg_perf,
        ROUND(AVG(job_satisfaction),2)   AS avg_sat,
        ROUND(AVG(attrition_flag)*100,2) AS attr_rate
    FROM employees
    GROUP BY department
),
dept_ranked AS (
    SELECT *,
        RANK() OVER (ORDER BY avg_perf DESC)   AS perf_rank,
        RANK() OVER (ORDER BY attr_rate ASC)   AS retention_rank,
        RANK() OVER (ORDER BY avg_salary DESC) AS salary_rank
    FROM dept_stats
)
SELECT * FROM dept_ranked ORDER BY perf_rank;

-- Q18: Experience Group vs Attrition (CASE + GROUP BY)
SELECT
    CASE
        WHEN experience_years BETWEEN 0  AND 2  THEN '0-2 yrs'
        WHEN experience_years BETWEEN 3  AND 5  THEN '3-5 yrs'
        WHEN experience_years BETWEEN 6  AND 10 THEN '6-10 yrs'
        WHEN experience_years BETWEEN 11 AND 20 THEN '11-20 yrs'
        ELSE '20+ yrs'
    END                                             AS exp_group,
    COUNT(*)                                        AS total,
    SUM(attrition_flag)                              AS attrited,
    ROUND(AVG(attrition_flag)*100, 2)               AS attrition_pct,
    ROUND(AVG(monthly_salary), 0)                   AS avg_salary
FROM employees
GROUP BY exp_group
ORDER BY MIN(experience_years);

-- Q19: Top 10 Highest Paid Active Employees
SELECT
    employee_name, department, job_role,
    monthly_salary, performance_label, experience_years,
    RANK() OVER (ORDER BY monthly_salary DESC) AS salary_rank
FROM employees
WHERE attrition = 'No'
ORDER BY monthly_salary DESC
LIMIT 10;

-- Q20: Satisfaction Heatmap (Department × Job Satisfaction Level)
SELECT
    department,
    satisfaction_label,
    job_satisfaction,
    COUNT(*)    AS count
FROM employees
GROUP BY department, satisfaction_label, job_satisfaction
ORDER BY department, job_satisfaction;
