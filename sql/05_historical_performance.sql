USE airline_analytics;

-- =====================================================
-- AIRLINE OPERATIONS & FINANCIAL PERFORMANCE ANALYTICS
-- 05. HISTORICAL PERFORMANCE
-- =====================================================

-- 01. Historical Period-wise Financial Performance Analysis

SELECT
    CASE
        WHEN Year BETWEEN 1995 AND 2000 THEN '1995-2000'
        WHEN Year BETWEEN 2001 AND 2006 THEN '2001-2006'
        WHEN Year BETWEEN 2007 AND 2012 THEN '2007-2012'
        WHEN Year BETWEEN 2013 AND 2018 THEN '2013-2018'
    END AS Historical_Period,
    COUNT(*) AS Total_Records,
    COUNT(DISTINCT Airline) AS Airlines,
    ROUND(SUM(Revenue), 2) AS Total_Revenue,
    ROUND(SUM(Expenses), 2) AS Total_Expenses,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND(AVG(Profit_Margin_Percent), 2) AS Average_Profit_Margin
FROM airline_data
GROUP BY Historical_Period
ORDER BY Historical_Period;

-- 02. Airline-wise Financial Stability Across Historical Periods

SELECT
    Airline,
    CASE
        WHEN Year BETWEEN 1995 AND 2000 THEN '1995-2000'
        WHEN Year BETWEEN 2001 AND 2006 THEN '2001-2006'
        WHEN Year BETWEEN 2007 AND 2012 THEN '2007-2012'
        WHEN Year BETWEEN 2013 AND 2018 THEN '2013-2018'
    END AS Historical_Period,
    COUNT(*) AS Financial_Years,
    SUM(CASE WHEN Profit > 0 THEN 1 ELSE 0 END) AS Profitable_Years,
    SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END) AS Loss_Making_Years,
    SUM(CASE WHEN Profit = 0 THEN 1 ELSE 0 END) AS Break_Even_Years,
    ROUND(
        SUM(CASE WHEN Profit > 0 THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    ) AS Profitability_Percentage
FROM airline_data
GROUP BY Airline, Historical_Period
ORDER BY Airline, Historical_Period;

-- 03. Overall Airline Financial Performance Scorecard

WITH Airline_Performance AS (
    SELECT
        Airline,
        COUNT(*) AS Financial_Years,
        ROUND(SUM(Revenue), 2) AS Total_Revenue,
        ROUND(SUM(Profit), 2) AS Total_Profit,
        ROUND(
            SUM(Profit) * 100.0 / NULLIF(SUM(Revenue), 0),
            2
        ) AS Overall_Profit_Margin,
        SUM(CASE WHEN Profit > 0 THEN 1 ELSE 0 END) AS Profitable_Years,
        ROUND(
            SUM(CASE WHEN Profit > 0 THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
            2
        ) AS Profitability_Percentage
    FROM airline_data
    GROUP BY Airline
)
SELECT
    Airline,
    Financial_Years,
    Total_Revenue,
    Total_Profit,
    Overall_Profit_Margin,
    Profitable_Years,
    Profitability_Percentage,
    RANK() OVER (ORDER BY Total_Revenue DESC) AS Revenue_Rank,
    RANK() OVER (ORDER BY Total_Profit DESC) AS Profit_Rank,
    RANK() OVER (ORDER BY Overall_Profit_Margin DESC) AS Margin_Rank,
    RANK() OVER (ORDER BY Profitability_Percentage DESC) AS Stability_Rank
FROM Airline_Performance
ORDER BY Profit_Rank;

-- 04. Average Annual Financial Performance by Airline

SELECT
    Airline,
    COUNT(*) AS Financial_Years,
    ROUND(AVG(Revenue), 2) AS Average_Annual_Revenue,
    ROUND(AVG(Expenses), 2) AS Average_Annual_Expenses,
    ROUND(AVG(Profit), 2) AS Average_Annual_Profit,
    ROUND(AVG(Profit_Margin_Percent), 2) AS Average_Annual_Profit_Margin
FROM airline_data
GROUP BY Airline
ORDER BY Average_Annual_Profit DESC;

-- 05. Best and Worst Financial Years by Airline

WITH Airline_Year_Ranking AS (
    SELECT
        Airline,
        Year,
        Revenue,
        Expenses,
        Profit,
        ROW_NUMBER() OVER (
            PARTITION BY Airline
            ORDER BY Profit DESC
        ) AS Best_Year_Rank,
        ROW_NUMBER() OVER (
            PARTITION BY Airline
            ORDER BY Profit ASC
        ) AS Worst_Year_Rank
    FROM airline_data
)
SELECT
    Airline,
    MAX(CASE WHEN Best_Year_Rank = 1 THEN Year END) AS Best_Profit_Year,
    ROUND(MAX(CASE WHEN Best_Year_Rank = 1 THEN Profit END), 2) AS Highest_Profit,
    MAX(CASE WHEN Worst_Year_Rank = 1 THEN Year END) AS Worst_Profit_Year,
    ROUND(MAX(CASE WHEN Worst_Year_Rank = 1 THEN Profit END), 2) AS Lowest_Profit
FROM Airline_Year_Ranking
GROUP BY Airline
ORDER BY Airline;

-- 06. Airline Revenue Contribution Analysis

WITH Airline_Revenue AS (
    SELECT
        Airline,
        SUM(Revenue) AS Total_Revenue
    FROM airline_data
    GROUP BY Airline
)
SELECT
    Airline,
    ROUND(Total_Revenue, 2) AS Total_Revenue,
    ROUND(
        Total_Revenue * 100.0 / SUM(Total_Revenue) OVER (),
        2
    ) AS Revenue_Contribution_Percent
FROM Airline_Revenue
ORDER BY Total_Revenue DESC;