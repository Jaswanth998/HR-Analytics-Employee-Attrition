CREATE DATABASE hr_analytics;

USE hr_analytics;

CREATE TABLE employees (
    Age INT,
    Attrition VARCHAR(5),
    BusinessTravel VARCHAR(50),
    DailyRate INT,
    Department VARCHAR(100),
    DistanceFromHome INT,
    Education INT,
    EducationField VARCHAR(100),
    EmployeeCount INT,
    EmployeeNumber INT PRIMARY KEY,
    EnvironmentSatisfaction INT,
    Gender VARCHAR(20),
    HourlyRate INT,
    JobInvolvement INT,
    JobLevel INT,
    JobRole VARCHAR(100),
    JobSatisfaction INT,
    MaritalStatus VARCHAR(30),
    MonthlyIncome INT,
    MonthlyRate INT,
    NumCompaniesWorked INT,
    Over18 VARCHAR(5),
    OverTime VARCHAR(5),
    PercentSalaryHike INT,
    PerformanceRating INT,
    RelationshipSatisfaction INT,
    StandardHours INT,
    StockOptionLevel INT,
    TotalWorkingYears INT,
    TrainingTimesLastYear INT,
    WorkLifeBalance INT,
    YearsAtCompany INT,
    YearsInCurrentRole INT,
    YearsSinceLastPromotion INT,
    YearsWithCurrManager INT
);



USE hr_analytics;

SELECT COUNT(*) AS total_employees
FROM `wa_fn-usec_-hr-employee-attrition`;


SELECT *
FROM `wa_fn-usec_-hr-employee-attrition`
LIMIT 10;


SELECT
    Attrition,
    COUNT(*) AS Employee_Count
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY Attrition;


SELECT
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate_Percentage
FROM `wa_fn-usec_-hr-employee-attrition`;



SELECT
    Department,
    COUNT(*) AS Employees_Left
FROM `wa_fn-usec_-hr-employee-attrition`
WHERE Attrition = 'Yes'
GROUP BY Department
ORDER BY Employees_Left DESC;


SELECT
    Gender,
    COUNT(*) AS Employees_Left
FROM `wa_fn-usec_-hr-employee-attrition`
WHERE Attrition = 'Yes'
GROUP BY Gender
ORDER BY Employees_Left DESC;

SELECT
    JobRole,
    COUNT(*) AS Employees_Left
FROM `wa_fn-usec_-hr-employee-attrition`
WHERE Attrition = 'Yes'
GROUP BY JobRole
ORDER BY Employees_Left DESC;


SELECT
    OverTime,
    COUNT(*) AS Employees_Left
FROM `wa_fn-usec_-hr-employee-attrition`
WHERE Attrition = 'Yes'
GROUP BY OverTime
ORDER BY Employees_Left DESC;

SELECT
    CASE
        WHEN `ï»¿Age` < 25 THEN 'Under 25'
        WHEN `ï»¿Age` BETWEEN 25 AND 34 THEN '25-34'
        WHEN `ï»¿Age` BETWEEN 35 AND 44 THEN '35-44'
        WHEN `ï»¿Age` BETWEEN 45 AND 54 THEN '45-54'
        ELSE '55 and Above'
    END AS Age_Group,
    COUNT(*) AS Employees_Left
FROM `wa_fn-usec_-hr-employee-attrition`
WHERE Attrition = 'Yes'
GROUP BY Age_Group
ORDER BY Employees_Left DESC;


SELECT
    MaritalStatus,
    COUNT(*) AS Employees_Left
FROM `wa_fn-usec_-hr-employee-attrition`
WHERE Attrition = 'Yes'
GROUP BY MaritalStatus
ORDER BY Employees_Left DESC;


SELECT
    BusinessTravel,
    COUNT(*) AS Employees_Left
FROM `wa_fn-usec_-hr-employee-attrition`
WHERE Attrition = 'Yes'
GROUP BY BusinessTravel
ORDER BY Employees_Left DESC;



SELECT
    JobSatisfaction,
    COUNT(*) AS Employees_Left
FROM `wa_fn-usec_-hr-employee-attrition`
WHERE Attrition = 'Yes'
GROUP BY JobSatisfaction
ORDER BY JobSatisfaction;


SELECT
    WorkLifeBalance,
    COUNT(*) AS Employees_Left
FROM `wa_fn-usec_-hr-employee-attrition`
WHERE Attrition = 'Yes'
GROUP BY WorkLifeBalance
ORDER BY WorkLifeBalance;


SELECT
    YearsAtCompany,
    COUNT(*) AS Employees_Left
FROM `wa_fn-usec_-hr-employee-attrition`
WHERE Attrition = 'Yes'
GROUP BY YearsAtCompany
ORDER BY YearsAtCompany;


SELECT
    YearsInCurrentRole,
    COUNT(*) AS Employees_Left
FROM `wa_fn-usec_-hr-employee-attrition`
WHERE Attrition = 'Yes'
GROUP BY YearsInCurrentRole
ORDER BY YearsInCurrentRole;


SELECT
    YearsSinceLastPromotion,
    COUNT(*) AS Employees_Left
FROM `wa_fn-usec_-hr-employee-attrition`
WHERE Attrition = 'Yes'
GROUP BY YearsSinceLastPromotion
ORDER BY YearsSinceLastPromotion;



SELECT
    DistanceFromHome,
    COUNT(*) AS Employees_Left
FROM `wa_fn-usec_-hr-employee-attrition`
WHERE Attrition = 'Yes'
GROUP BY DistanceFromHome
ORDER BY DistanceFromHome;



SELECT
    CASE
        WHEN MonthlyIncome < 3000 THEN 'Below 3K'
        WHEN MonthlyIncome < 5000 THEN '3K-5K'
        WHEN MonthlyIncome < 8000 THEN '5K-8K'
        WHEN MonthlyIncome < 12000 THEN '8K-12K'
        ELSE 'Above 12K'
    END AS Income_Group,
    COUNT(*) AS Employees_Left
FROM `wa_fn-usec_-hr-employee-attrition`
WHERE Attrition = 'Yes'
GROUP BY Income_Group
ORDER BY Employees_Left DESC;



SELECT
    EducationField,
    COUNT(*) AS Employees_Left
FROM `wa_fn-usec_-hr-employee-attrition`
WHERE Attrition = 'Yes'
GROUP BY EducationField
ORDER BY Employees_Left DESC;



SELECT
    Education,
    COUNT(*) AS Employees_Left
FROM `wa_fn-usec_-hr-employee-attrition`
WHERE Attrition = 'Yes'
GROUP BY Education
ORDER BY Education;



SELECT
    EnvironmentSatisfaction,
    COUNT(*) AS Employees_Left
FROM `wa_fn-usec_-hr-employee-attrition`
WHERE Attrition = 'Yes'
GROUP BY EnvironmentSatisfaction
ORDER BY EnvironmentSatisfaction;


SELECT
    JobInvolvement,
    COUNT(*) AS Employees_Left
FROM `wa_fn-usec_-hr-employee-attrition`
WHERE Attrition = 'Yes'
GROUP BY JobInvolvement
ORDER BY JobInvolvement;


SELECT
    JobLevel,
    COUNT(*) AS Employees_Left
FROM `wa_fn-usec_-hr-employee-attrition`
WHERE Attrition = 'Yes'
GROUP BY JobLevel
ORDER BY JobLevel;


SELECT
    JobRole,
    Gender,
    COUNT(*) AS Employees_Left
FROM `wa_fn-usec_-hr-employee-attrition`
WHERE Attrition = 'Yes'
GROUP BY JobRole, Gender
ORDER BY JobRole, Gender;



SELECT
    Department,
    JobLevel,
    COUNT(*) AS Employees_Left
FROM `wa_fn-usec_-hr-employee-attrition`
WHERE Attrition = 'Yes'
GROUP BY Department, JobLevel
ORDER BY Department, JobLevel;



DESCRIBE `wa_fn-usec_-hr-employee-attrition`;



ALTER TABLE `wa_fn-usec_-hr-employee-attrition`
RENAME COLUMN `ï»¿Age` TO Age;



SELECT
    COLUMN_NAME,
    HEX(COLUMN_NAME)
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_SCHEMA = DATABASE()
AND TABLE_NAME = 'wa_fn-usec_-hr-employee-attrition';



SELECT
    Gender,
    CASE
        WHEN `Age` < 25 THEN 'Under 25'
        WHEN `Age` BETWEEN 25 AND 34 THEN '25-34'
        WHEN `Age` BETWEEN 35 AND 44 THEN '35-44'
        WHEN `Age` BETWEEN 45 AND 54 THEN '45-54'
        ELSE '55 and Above'
    END AS Age_Group,
    COUNT(*) AS Employees_Left
FROM `wa_fn-usec_-hr-employee-attrition`
WHERE Attrition = 'Yes'
GROUP BY Gender, Age_Group
ORDER BY Gender, Age_Group;



SELECT
    Gender,
    CASE
        WHEN `Age` < 25 THEN 'Under 25'
        WHEN `Age` BETWEEN 25 AND 34 THEN '25-34'
        WHEN `Age` BETWEEN 35 AND 44 THEN '35-44'
        WHEN `Age` BETWEEN 45 AND 54 THEN '45-54'
        ELSE '55 and Above'
    END AS Age_Group,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
    
    
    
SELECT
    Gender,
    OverTime,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY Gender, OverTime
ORDER BY Attrition_Rate DESC;



SELECT
    JobSatisfaction,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY JobSatisfaction
ORDER BY JobSatisfaction;




SELECT
    WorkLifeBalance,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY WorkLifeBalance
ORDER BY WorkLifeBalance;




SELECT
    CASE
        WHEN MonthlyIncome < 3000 THEN 'Below 3K'
        WHEN MonthlyIncome < 5000 THEN '3K-5K'
        WHEN MonthlyIncome < 8000 THEN '5K-8K'
        WHEN MonthlyIncome < 12000 THEN '8K-12K'
        ELSE 'Above 12K'
    END AS Income_Group,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY Income_Group
ORDER BY Attrition_Rate DESC;



SELECT
    JobLevel,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY JobLevel
ORDER BY JobLevel;




SELECT
    Gender,
    OverTime,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY Gender, OverTime
ORDER BY Attrition_Rate DESC;




SELECT
    Gender,
    CASE
        WHEN Age < 25 THEN 'Under 25'
        WHEN Age BETWEEN 25 AND 34 THEN '25-34'
        WHEN Age BETWEEN 35 AND 44 THEN '35-44'
        WHEN Age BETWEEN 45 AND 54 THEN '45-54'
        ELSE '55 and Above'
    END AS Age_Group,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY Gender, Age_Group
ORDER BY Gender, Age_Group;




SELECT
    YearsAtCompany,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY YearsAtCompany
ORDER BY YearsAtCompany;




SELECT
    YearsSinceLastPromotion,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY YearsSinceLastPromotion
ORDER BY YearsSinceLastPromotion;



SELECT
    DistanceFromHome,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY DistanceFromHome
ORDER BY DistanceFromHome;




SELECT
    EducationField,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY EducationField
ORDER BY Attrition_Rate DESC;




SELECT
    Education,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY Education
ORDER BY Education;



SELECT
    EnvironmentSatisfaction,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY EnvironmentSatisfaction
ORDER BY EnvironmentSatisfaction;



SELECT
    JobInvolvement,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY JobInvolvement
ORDER BY JobInvolvement;


SELECT
    JobSatisfaction,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY JobSatisfaction
ORDER BY JobSatisfaction;



SELECT
    PerformanceRating,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY PerformanceRating
ORDER BY PerformanceRating;



SELECT
    RelationshipSatisfaction,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY RelationshipSatisfaction
ORDER BY RelationshipSatisfaction;



SELECT
    TrainingTimesLastYear,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY TrainingTimesLastYear
ORDER BY TrainingTimesLastYear;



SELECT
    NumCompaniesWorked,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY NumCompaniesWorked
ORDER BY NumCompaniesWorked;




SELECT
    TotalWorkingYears,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY TotalWorkingYears
ORDER BY TotalWorkingYears;



SELECT
    YearsWithCurrManager,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY YearsWithCurrManager
ORDER BY YearsWithCurrManager;




WITH EmployeeTenure AS (
    SELECT
        CASE
            WHEN YearsAtCompany <= 2 THEN '0–2 Years'
            WHEN YearsAtCompany <= 5 THEN '3–5 Years'
            WHEN YearsAtCompany <= 10 THEN '6–10 Years'
            ELSE 'Above 10 Years'
        END AS Tenure_Group,
        Attrition
    FROM `wa_fn-usec_-hr-employee-attrition`
)
SELECT
    Tenure_Group,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM EmployeeTenure
GROUP BY Tenure_Group
ORDER BY
    CASE Tenure_Group
        WHEN '0–2 Years' THEN 1
        WHEN '3–5 Years' THEN 2
        WHEN '6–10 Years' THEN 3
        ELSE 4
    END;
    
    
    
    
    WITH DepartmentAttrition AS (
    SELECT
        Department,
        COUNT(*) AS Total_Employees,
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
        ROUND(
            SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
            * 100.0 / COUNT(*), 2
        ) AS Attrition_Rate
    FROM `wa_fn-usec_-hr-employee-attrition`
    GROUP BY Department
)
SELECT
    Department,
    Total_Employees,
    Employees_Left,
    Attrition_Rate,
    RANK() OVER (ORDER BY Attrition_Rate DESC) AS Attrition_Rank
FROM DepartmentAttrition
ORDER BY Attrition_Rank;




WITH JobRoleAttrition AS (
    SELECT
        JobRole,
        COUNT(*) AS Total_Employees,
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
        ROUND(
            SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
            * 100.0 / COUNT(*), 2
        ) AS Attrition_Rate
    FROM `wa_fn-usec_-hr-employee-attrition`
    GROUP BY JobRole
)
SELECT
    JobRole,
    Total_Employees,
    Employees_Left,
    Attrition_Rate,
    DENSE_RANK() OVER (ORDER BY Attrition_Rate DESC) AS Attrition_Rank
FROM JobRoleAttrition
ORDER BY Attrition_Rank;




SELECT
    EmployeeNumber,
    Department,
    JobRole,
    MonthlyIncome,
    ROW_NUMBER() OVER (
        PARTITION BY Department
        ORDER BY MonthlyIncome DESC
    ) AS Salary_Rank
FROM `wa_fn-usec_-hr-employee-attrition`
ORDER BY Department, Salary_Rank;




WITH SalaryRanking AS (
    SELECT
        EmployeeNumber,
        Department,
        JobRole,
        MonthlyIncome,
        ROW_NUMBER() OVER (
            PARTITION BY Department
            ORDER BY MonthlyIncome DESC
        ) AS Salary_Rank
    FROM `wa_fn-usec_-hr-employee-attrition`
)
SELECT
    EmployeeNumber,
    Department,
    JobRole,
    MonthlyIncome,
    Salary_Rank
FROM SalaryRanking
WHERE Salary_Rank <= 3
ORDER BY Department, Salary_Rank;




SELECT
    Department,
    COUNT(*) AS Total_Employees,
    ROUND(AVG(MonthlyIncome), 2) AS Average_Monthly_Salary,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY Department
ORDER BY Attrition_Rate DESC;




WITH SalaryGroups AS (
    SELECT
        EmployeeNumber,
        MonthlyIncome,
        Attrition,
        NTILE(4) OVER (
            ORDER BY MonthlyIncome
        ) AS Salary_Quartile
    FROM `wa_fn-usec_-hr-employee-attrition`
)
SELECT
    Salary_Quartile,
    COUNT(*) AS Total_Employees,
    ROUND(AVG(MonthlyIncome), 2) AS Average_Monthly_Salary,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM SalaryGroups
GROUP BY Salary_Quartile
ORDER BY Salary_Quartile;






SELECT
    PercentSalaryHike,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY PercentSalaryHike
ORDER BY PercentSalaryHike;






SELECT
    StockOptionLevel,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY StockOptionLevel
ORDER BY StockOptionLevel;






WITH DailyRateGroups AS (
    SELECT
        CASE
            WHEN DailyRate < 500 THEN 'Below 500'
            WHEN DailyRate < 1000 THEN '500–999'
            ELSE '1000 and Above'
        END AS Daily_Rate_Group,
        Attrition
    FROM `wa_fn-usec_-hr-employee-attrition`
)
SELECT
    Daily_Rate_Group,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM DailyRateGroups
GROUP BY Daily_Rate_Group
ORDER BY
    CASE Daily_Rate_Group
        WHEN 'Below 500' THEN 1
        WHEN '500–999' THEN 2
        ELSE 3
    END;
    
    
    
    
    
    WITH HourlyRateGroups AS (
    SELECT
        CASE
            WHEN HourlyRate < 50 THEN 'Below 50'
            WHEN HourlyRate < 75 THEN '50–74'
            ELSE '75 and Above'
        END AS Hourly_Rate_Group,
        Attrition
    FROM `wa_fn-usec_-hr-employee-attrition`
)
SELECT
    Hourly_Rate_Group,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM HourlyRateGroups
GROUP BY Hourly_Rate_Group
ORDER BY
    CASE Hourly_Rate_Group
        WHEN 'Below 50' THEN 1
        WHEN '50–74' THEN 2
        ELSE 3
    END;
    
    
    
    
    
    
    
    WITH MonthlyRateGroups AS (
    SELECT
        CASE
            WHEN MonthlyRate < 10000 THEN 'Below 10000'
            WHEN MonthlyRate < 20000 THEN '10000–19999'
            ELSE '20000 and Above'
        END AS Monthly_Rate_Group,
        Attrition
    FROM `wa_fn-usec_-hr-employee-attrition`
)
SELECT
    Monthly_Rate_Group,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM MonthlyRateGroups
GROUP BY Monthly_Rate_Group
ORDER BY
    CASE Monthly_Rate_Group
        WHEN 'Below 10000' THEN 1
        WHEN '10000–19999' THEN 2
        ELSE 3
    END;
    
    
    
    
    
    
    
    
 WITH DepartmentStats AS (
    SELECT
        Department,
        COUNT(*) AS Total_Employees,
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
        ROUND(
            SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
            * 100.0 / COUNT(*), 2
        ) AS Department_Attrition_Rate
    FROM `wa_fn-usec_-hr-employee-attrition`
    GROUP BY Department
),
OverallStats AS (
    SELECT
        ROUND(
            SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
            * 100.0 / COUNT(*), 2
        ) AS Overall_Attrition_Rate
    FROM `wa_fn-usec_-hr-employee-attrition`
)
SELECT
    d.Department,
    d.Total_Employees,
    d.Employees_Left,
    d.Department_Attrition_Rate,
    o.Overall_Attrition_Rate,
    ROUND(
        d.Department_Attrition_Rate - o.Overall_Attrition_Rate, 2
    ) AS Difference_From_Overall
FROM DepartmentStats d
CROSS JOIN OverallStats o
ORDER BY Difference_From_Overall DESC;





CREATE OR REPLACE VIEW vw_department_attrition AS
SELECT
    Department,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    SUM(CASE WHEN Attrition = 'No' THEN 1 ELSE 0 END) AS Employees_Stayed,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY Department;





SELECT *
FROM vw_department_attrition;




CREATE OR REPLACE VIEW vw_jobrole_attrition AS
SELECT
    JobRole,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    SUM(CASE WHEN Attrition = 'No' THEN 1 ELSE 0 END) AS Employees_Stayed,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY JobRole;


SELECT *
FROM vw_jobrole_attrition
ORDER BY Attrition_Rate DESC;





CREATE OR REPLACE VIEW vw_overtime_attrition AS
SELECT
    OverTime,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    SUM(CASE WHEN Attrition = 'No' THEN 1 ELSE 0 END) AS Employees_Stayed,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY OverTime;




SELECT *
FROM vw_overtime_attrition
ORDER BY Attrition_Rate DESC;






CREATE OR REPLACE VIEW vw_agegroup_attrition AS
SELECT
    CASE
        WHEN Age < 25 THEN 'Under 25'
        WHEN Age <= 34 THEN '25–34'
        WHEN Age <= 44 THEN '35–44'
        WHEN Age <= 54 THEN '45–54'
        ELSE '55+'
    END AS Age_Group,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY Age_Group;



SELECT *
FROM vw_agegroup_attrition;





CREATE OR REPLACE VIEW vw_hr_overall_kpis AS
SELECT
    COUNT(*) AS Total_Employees,

    SUM(CASE WHEN Attrition = 'Yes'
        THEN 1 ELSE 0 END) AS Employees_Left,

    SUM(CASE WHEN Attrition = 'No'
        THEN 1 ELSE 0 END) AS Employees_Stayed,

    ROUND(
        SUM(CASE WHEN Attrition = 'Yes'
            THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate,

    ROUND(AVG(Age), 2) AS Average_Age,

    ROUND(AVG(MonthlyIncome), 2) AS Average_Monthly_Income

FROM `wa_fn-usec_-hr-employee-attrition`;




SELECT *
FROM vw_hr_overall_kpis;








SELECT
    COUNT(*) AS Total_Rows,

    COUNT(DISTINCT EmployeeNumber) AS Unique_Employees,

    SUM(CASE WHEN Attrition IS NULL
        THEN 1 ELSE 0 END) AS Missing_Attrition,

    SUM(CASE WHEN Age IS NULL
        THEN 1 ELSE 0 END) AS Missing_Age,

    SUM(CASE WHEN MonthlyIncome IS NULL
        THEN 1 ELSE 0 END) AS Missing_Monthly_Income,

    SUM(CASE WHEN Department IS NULL
        THEN 1 ELSE 0 END) AS Missing_Department

FROM `wa_fn-usec_-hr-employee-attrition`;





SELECT
    EmployeeNumber,
    COUNT(*) AS Duplicate_Count
FROM `wa_fn-usec_-hr-employee-attrition`
GROUP BY EmployeeNumber
HAVING COUNT(*) > 1;




SELECT
    COUNT(DISTINCT EmployeeCount) AS EmployeeCount_Unique,
    COUNT(DISTINCT Over18) AS Over18_Unique,
    COUNT(DISTINCT StandardHours) AS StandardHours_Unique
FROM `wa_fn-usec_-hr-employee-attrition`;




SELECT
    TABLE_NAME AS View_Name
FROM INFORMATION_SCHEMA.VIEWS
WHERE TABLE_SCHEMA = 'hr_analytics'
ORDER BY TABLE_NAME;