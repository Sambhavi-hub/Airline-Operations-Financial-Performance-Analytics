-- =====================================================
-- AIRLINE OPERATIONS & FINANCIAL PERFORMANCE ANALYTICS
-- SQL DATA EXPLORATION
-- =====================================================

-- 01. Basic Data Exploration
-- Database: airline_analytics
-- Table: airline_data
-- Period: 1995-2018

USE airline_analytics;

-- 01. View the first 10 records
SELECT *
FROM airline_data
LIMIT 10;

-- 02. Basic dataset statistics
SELECT
    COUNT(*) AS Total_Records,
    MIN(Year) AS First_Year,
    MAX(Year) AS Last_Year,
    COUNT(DISTINCT Airline) AS Total_Airlines
FROM airline_data;

-- 03. Airline-wise record coverage
SELECT
    Airline,
    COUNT(*) AS Total_Records,
    MIN(Year) AS First_Year,
    MAX(Year) AS Last_Year
FROM airline_data
GROUP BY Airline
ORDER BY Total_Records DESC;

-- 04. Top 10 airlines by total revenue
SELECT
    Airline,
    COUNT(*) AS Financial_Years,
    ROUND(SUM(Revenue), 2) AS Total_Revenue,
    ROUND(AVG(Revenue), 2) AS Average_Annual_Revenue,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM airline_data
GROUP BY Airline
ORDER BY Total_Revenue DESC
LIMIT 10;