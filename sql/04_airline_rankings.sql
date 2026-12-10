USE airline_analytics;

-- =====================================================
-- AIRLINE OPERATIONS & FINANCIAL PERFORMANCE ANALYTICS
-- 04. AIRLINE RANKINGS
-- =====================================================

-- 01. Top 3 Airlines by Revenue in Each Year

WITH Airline_Rankings AS (
    SELECT
        Year,
        Airline,
        Revenue,
        RANK() OVER (
            PARTITION BY Year
            ORDER BY Revenue DESC
        ) AS Revenue_Rank
    FROM airline_data
)
SELECT
    Year,
    Airline,
    ROUND(Revenue, 2) AS Revenue,
    Revenue_Rank
FROM Airline_Rankings
WHERE Revenue_Rank <= 3
ORDER BY Year, Revenue_Rank;

-- 02. Highest-Revenue Airline in Each Year

WITH Airline_Rankings AS (
    SELECT
        Year,
        Airline,
        Revenue,
        RANK() OVER (
            PARTITION BY Year
            ORDER BY Revenue DESC
        ) AS Revenue_Rank
    FROM airline_data
)
SELECT
    Year,
    Airline,
    ROUND(Revenue, 2) AS Revenue,
    Revenue_Rank
FROM Airline_Rankings
WHERE Revenue_Rank = 1
ORDER BY Year, Revenue_Rank;

-- 03. Understanding RANK() vs DENSE_RANK()

SELECT
    Airline,
    Revenue,

    RANK() OVER (
        ORDER BY Revenue DESC
    ) AS Normal_Rank,

    DENSE_RANK() OVER (
        ORDER BY Revenue DESC
    ) AS `Dense_Rank`

FROM (
    SELECT 'Airline A' AS Airline, 1000 AS Revenue
    UNION ALL
    SELECT 'Airline B', 900
    UNION ALL
    SELECT 'Airline C', 900
    UNION ALL
    SELECT 'Airline D', 800
) AS Sample_Data;

-- 04. Rank All Airlines by Revenue Within Each Year Using DENSE_RANK()

SELECT
    Year,
    Airline,
    ROUND(Revenue, 2) AS Revenue,
    DENSE_RANK() OVER (
        PARTITION BY Year
        ORDER BY Revenue DESC
    ) AS Dense_Revenue_Rank
FROM airline_data
ORDER BY Year, Dense_Revenue_Rank;

-- 05. Assign Row Numbers to Airlines by Revenue Within Each Year

SELECT
    Year,
    Airline,
    ROUND(Revenue, 2) AS Revenue,
    ROW_NUMBER() OVER (
        PARTITION BY Year
        ORDER BY Revenue DESC
    ) AS Revenue_Row_Number
FROM airline_data
ORDER BY Year, Revenue_Row_Number;

-- 06. Identify Top Revenue Airline for Each Year Using ROW_NUMBER()

WITH Airline_Ranking AS (
    SELECT
        Year,
        Airline,
        Revenue,
        ROW_NUMBER() OVER (
            PARTITION BY Year
            ORDER BY Revenue DESC
        ) AS Row_Num
    FROM airline_data
)
SELECT
    Year,
    Airline,
    ROUND(Revenue, 2) AS Revenue
FROM Airline_Ranking
WHERE Row_Num = 1
ORDER BY Year;

-- 07. Check for Tied Airline Revenue Values Within Each Year

SELECT
    Year,
    Revenue,
    COUNT(*) AS Airlines_Count
FROM airline_data
GROUP BY Year, Revenue
HAVING COUNT(*) > 1
ORDER BY Year, Revenue DESC;

-- 07. Check for Tied Airline Revenue Values Within Each Year

SELECT
    Year,
    Revenue,
    COUNT(*) AS Airlines_Count
FROM airline_data
GROUP BY Year, Revenue
HAVING COUNT(*) > 1
ORDER BY Year, Revenue DESC;

-- 08. Top 3 Airlines by Yearly Profit

WITH Airline_Profit_Ranking AS (
    SELECT
        Year,
        Airline,
        Profit,
        RANK() OVER (
            PARTITION BY Year
            ORDER BY Profit DESC
        ) AS Profit_Rank
    FROM airline_data
)

SELECT
    Year,
    Airline,
    ROUND(Profit, 2) AS Total_Profit,
    Profit_Rank
FROM Airline_Profit_Ranking
WHERE Profit_Rank <= 3
ORDER BY Year, Profit_Rank;

-- 09. Top 3 Airlines by Yearly Profit Margin

WITH Airline_Margin_Ranking AS (
    SELECT
        Year,
        Airline,
        Revenue,
        Profit,
        Profit_Margin_Percent,
        RANK() OVER (
            PARTITION BY Year
            ORDER BY Profit_Margin_Percent DESC
        ) AS Margin_Rank
    FROM airline_data
)

SELECT
    Year,
    Airline,
    ROUND(Revenue, 2) AS Revenue,
    ROUND(Profit, 2) AS Profit,
    ROUND(Profit_Margin_Percent, 2) AS Profit_Margin,
    Margin_Rank
FROM Airline_Margin_Ranking
WHERE Margin_Rank <= 3
ORDER BY Year, Margin_Rank;