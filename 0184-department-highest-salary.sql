-- 184. Department Highest Salary
-- Problem: https://leetcode.com/problems/department-highest-salary/
-- Submitted: 2026-12-24 12:23 EST
-- Intuition: Retain employees whose salary equals their department maximum.
-- Approach: Join department names and filter with a correlated maximum-salary subquery.

-- Goal: return employees with the highest salary in each department.
-- Rules: include all employees tied for the highest salary.
-- Intuition: join Employee and Department using the department ID.
-- For each employee, find the max salary within their department
-- and only keep them if their salary equals that max.

SELECT
    d.name AS Department,
    e.name AS Employee,
    e.salary AS Salary
FROM Employee AS e
JOIN Department AS d
    ON e.departmentId = d.id
WHERE e.salary = (
    SELECT MAX(salary)
    FROM Employee
    WHERE departmentId = e.departmentId
);
