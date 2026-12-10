USE airline_analytics;

-- =====================================================
-- AIRLINE OPERATIONS & FINANCIAL PERFORMANCE ANALYTICS
-- 06. DATA QUALITY AND VALIDATION
-- =====================================================

-- MAIN TABLE: airline_data (315 records)
-- STAGING TABLE: airline_data_staging (384 records)

-- 01. Main Table Record Count and Dataset Coverage

SELECT
    COUNT(*) AS Total_Records,
    COUNT(DISTINCT Airline) AS Total_Airlines,
    COUNT(DISTINCT Year) AS Total_Years,
    MIN(Year) AS First_Year,
    MAX(Year) AS Last_Year,
    COUNT(DISTINCT CONCAT(Year, '-', Airline)) AS Unique_Airline_Year_Records
FROM airline_data;

-- 02. Check for Duplicate Airline-Year Records

SELECT
    Year,
    Airline,
    COUNT(*) AS Duplicate_Count
FROM airline_data
GROUP BY Year, Airline
HAVING COUNT(*) > 1;

-- 03. Check for NULL Values in Main Table

SELECT
    SUM(CASE WHEN Year IS NULL THEN 1 ELSE 0 END) AS Missing_Year,
    SUM(CASE WHEN Airline IS NULL THEN 1 ELSE 0 END) AS Missing_Airline,
    SUM(CASE WHEN Revenue IS NULL THEN 1 ELSE 0 END) AS Missing_Revenue,
    SUM(CASE WHEN Expenses IS NULL THEN 1 ELSE 0 END) AS Missing_Expenses,
    SUM(CASE WHEN Passengers IS NULL THEN 1 ELSE 0 END) AS Missing_Passengers,
    SUM(CASE WHEN Profit IS NULL THEN 1 ELSE 0 END) AS Missing_Profit,
    SUM(CASE WHEN Profit_Margin_Percent IS NULL THEN 1 ELSE 0 END) AS Missing_Profit_Margin
FROM airline_data;

-- 04. Validate Profit Calculation

SELECT
    COUNT(*) AS Total_Records,
    SUM(
        CASE
            WHEN ROUND(Profit, 2) = ROUND(Revenue - Expenses, 2)
            THEN 1
            ELSE 0
        END
    ) AS Correct_Profit_Records,
    SUM(
        CASE
            WHEN ROUND(Profit, 2) <> ROUND(Revenue - Expenses, 2)
            THEN 1
            ELSE 0
        END
    ) AS Incorrect_Profit_Records
FROM airline_data;

-- 05. Validate Profit Margin Calculation

SELECT
    COUNT(*) AS Total_Records,
    SUM(
        CASE
            WHEN ROUND(Profit_Margin_Percent, 2) =
                 ROUND((Profit / NULLIF(Revenue, 0)) * 100, 2)
            THEN 1
            ELSE 0
        END
    ) AS Correct_Margin_Records,
    SUM(
        CASE
            WHEN ROUND(Profit_Margin_Percent, 2) <>
                 ROUND((Profit / NULLIF(Revenue, 0)) * 100, 2)
            THEN 1
            ELSE 0
        END
    ) AS Incorrect_Margin_Records
FROM airline_data;

-- 06. Check Negative and Zero Values in Main Table

SELECT
    SUM(CASE WHEN Revenue < 0 THEN 1 ELSE 0 END) AS Negative_Revenue,
    SUM(CASE WHEN Expenses < 0 THEN 1 ELSE 0 END) AS Negative_Expenses,
    SUM(CASE WHEN Passengers < 0 THEN 1 ELSE 0 END) AS Negative_Passengers,
    SUM(CASE WHEN Revenue = 0 THEN 1 ELSE 0 END) AS Zero_Revenue,
    SUM(CASE WHEN Expenses = 0 THEN 1 ELSE 0 END) AS Zero_Expenses
FROM airline_data;

-- 07. Validate Financial Analysis Status in Main Table

SELECT
    Financial_Analysis_Status,
    COUNT(*) AS Total_Records
FROM airline_data
GROUP BY Financial_Analysis_Status;

-- 08. Validate Staging Table Record Count and Coverage

SELECT
    COUNT(*) AS Total_Records,
    COUNT(DISTINCT Airline) AS Total_Airlines,
    COUNT(DISTINCT Year) AS Total_Years,
    MIN(Year) AS First_Year,
    MAX(Year) AS Last_Year,
    SUM(CASE WHEN Financial_Analysis_Status = 'Include' THEN 1 ELSE 0 END) AS Include_Records,
    SUM(CASE WHEN Financial_Analysis_Status = 'Review' THEN 1 ELSE 0 END) AS Review_Records
FROM airline_data_staging;

-- 09. Validate Missing-Value Markers in Staging Table

SELECT
    SUM(CASE WHEN Profit_Margin_Percent = 'MISSING' THEN 1 ELSE 0 END)
        AS Missing_Profit_Margin,
    SUM(CASE WHEN Revenue_Per_Passenger = 'MISSING' THEN 1 ELSE 0 END)
        AS Missing_Revenue_Per_Passenger,
    SUM(CASE WHEN Expenses_Per_Passenger = 'MISSING' THEN 1 ELSE 0 END)
        AS Missing_Expenses_Per_Passenger
FROM airline_data_staging;

-- 10. Check for Duplicate Airline-Year Records in Staging Table

SELECT
    Year,
    Airline,
    COUNT(*) AS Duplicate_Count
FROM airline_data_staging
GROUP BY Year, Airline
HAVING COUNT(*) > 1;

-- 11. Validate Financial Data Classification in Staging Table

SELECT
    Financial_Analysis_Status,
    COUNT(*) AS Total_Records,
    SUM(
        CASE
            WHEN Revenue = 0 AND Expenses = 0 THEN 1
            ELSE 0
        END
    ) AS Zero_Financial_Records,
    SUM(
        CASE
            WHEN Revenue > 0 OR Expenses > 0 THEN 1
            ELSE 0
        END
    ) AS Non_Zero_Financial_Records
FROM airline_data_staging
GROUP BY Financial_Analysis_Status
ORDER BY Financial_Analysis_Status;

-- 12. Validate Passenger Availability in Staging Table

SELECT
    COUNT(*) AS Total_Records,
    SUM(CASE WHEN Passengers > 0 THEN 1 ELSE 0 END)
        AS Positive_Passenger_Records,
    SUM(CASE WHEN Passengers = 0 THEN 1 ELSE 0 END)
        AS Zero_Passenger_Records,
    SUM(CASE WHEN Passengers IS NULL THEN 1 ELSE 0 END)
        AS Missing_Passenger_Records
FROM airline_data_staging;

-- 13. Validate Profit Calculation in Staging Table

SELECT
    COUNT(*) AS Total_Records,
    SUM(
        CASE
            WHEN ROUND(Profit, 2) = ROUND(Revenue - Expenses, 2)
            THEN 1 ELSE 0
        END
    ) AS Correct_Profit_Records,
    SUM(
        CASE
            WHEN ROUND(Profit, 2) <> ROUND(Revenue - Expenses, 2)
            THEN 1 ELSE 0
        END
    ) AS Incorrect_Profit_Records
FROM airline_data_staging;

-- 14. Compare Airline and Year Coverage Between Main and Staging Tables

SELECT
    'Main Table' AS Table_Name,
    COUNT(DISTINCT Airline) AS Total_Airlines,
    MIN(Year) AS First_Year,
    MAX(Year) AS Last_Year
FROM airline_data

UNION ALL

SELECT
    'Staging Table',
    COUNT(DISTINCT Airline),
    MIN(Year),
    MAX(Year)
FROM airline_data_staging;

-- 15. Compare Airline Names Between Main and Staging Tables

SELECT
    'Main Only' AS Comparison,
    Airline
FROM airline_data
WHERE Airline NOT IN (
    SELECT Airline
    FROM airline_data_staging
)

UNION ALL

SELECT
    'Staging Only' AS Comparison,
    Airline
FROM airline_data_staging
WHERE Airline NOT IN (
    SELECT Airline
    FROM airline_data
);