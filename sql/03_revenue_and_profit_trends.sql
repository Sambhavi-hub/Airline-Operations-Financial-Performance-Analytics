USE airline_analytics;

-- =====================================================
-- AIRLINE OPERATIONS & FINANCIAL PERFORMANCE ANALYTICS
-- 03. REVENUE AND PROFIT TRENDS
-- =====================================================

-- 01. Yearly Revenue Growth Analysis

WITH Yearly_Revenue AS (
    SELECT
        Year,
        SUM(Revenue) AS Total_Revenue
    FROM airline_data
    GROUP BY Year
),
Revenue_Comparison AS (
    SELECT
        Year,
        Total_Revenue,
        LAG(Total_Revenue) OVER (ORDER BY Year) AS Previous_Year_Revenue
    FROM Yearly_Revenue
)
SELECT
    Year,
    ROUND(Total_Revenue, 2) AS Total_Revenue,
    ROUND(Previous_Year_Revenue, 2) AS Previous_Year_Revenue,
    ROUND(
        (Total_Revenue - Previous_Year_Revenue) * 100.0 /
        NULLIF(Previous_Year_Revenue, 0),
        2
    ) AS Revenue_Growth_Percent
FROM Revenue_Comparison
ORDER BY Year;


-- 02. Next-Year Revenue Growth Analysis

WITH Yearly_Revenue AS (
    SELECT
        Year,
        SUM(Revenue) AS Total_Revenue
    FROM airline_data
    GROUP BY Year
),
Revenue_Comparison AS (
    SELECT
        Year,
        Total_Revenue,
        LEAD(Total_Revenue) OVER (ORDER BY Year) AS Next_Year_Revenue
    FROM Yearly_Revenue
)
SELECT
    Year,
    ROUND(Total_Revenue, 2) AS Total_Revenue,
    ROUND(Next_Year_Revenue, 2) AS Next_Year_Revenue,
    ROUND(
        (Next_Year_Revenue - Total_Revenue) * 100.0 /
        NULLIF(Total_Revenue, 0),
        2
    ) AS Next_Year_Growth_Percent
FROM Revenue_Comparison
ORDER BY Year;

-- 03. Airline-wise Year-over-Year Revenue Growth

WITH Airline_Revenue AS (
    SELECT
        Airline,
        Year,
        Revenue,
        LAG(Revenue) OVER (
            PARTITION BY Airline
            ORDER BY Year
        ) AS Previous_Year_Revenue,
        LAG(Year) OVER (
            PARTITION BY Airline
            ORDER BY Year
        ) AS Previous_Year
    FROM airline_data
)
SELECT
    Airline,
    Year,
    ROUND(Revenue, 2) AS Current_Revenue,
    Previous_Year,
    ROUND(Previous_Year_Revenue, 2) AS Previous_Revenue,
    ROUND(
        (Revenue - Previous_Year_Revenue) * 100.0 /
        NULLIF(Previous_Year_Revenue, 0),
        2
    ) AS Revenue_Growth_Percent
FROM Airline_Revenue
WHERE Previous_Year = Year - 1
ORDER BY Airline, Year;

-- 04. Airline-wise Cumulative Revenue Analysis
SELECT
    Airline,
    Year,
    ROUND(Revenue, 2) AS Annual_Revenue,
    ROUND(
        SUM(Revenue) OVER (
            PARTITION BY Airline
            ORDER BY Year
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
        ),
        2
    ) AS Cumulative_Revenue
FROM airline_data
ORDER BY Airline, Year;

-- 05. Overall Yearly Cumulative Revenue Analysis

WITH Yearly_Revenue AS (
    SELECT
        Year,
        SUM(Revenue) AS Total_Revenue
    FROM airline_data
    GROUP BY Year
)
SELECT
    Year,
    ROUND(Total_Revenue, 2) AS Total_Revenue,
    ROUND(
        SUM(Total_Revenue) OVER (
            ORDER BY Year
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
        ),
        2
    ) AS Cumulative_Revenue
FROM Yearly_Revenue
ORDER BY Year;

-- 06. Airline-wise Year-over-Year Profit Margin Change

WITH Airline_Margin_Comparison AS (
    SELECT
        Airline,
        Year,
        Profit_Margin_Percent,
        LAG(Profit_Margin_Percent) OVER (
            PARTITION BY Airline
            ORDER BY Year
        ) AS Previous_Year_Margin,
        LAG(Year) OVER (
            PARTITION BY Airline
            ORDER BY Year
        ) AS Previous_Year
    FROM airline_data
)
SELECT
    Airline,
    Year,
    ROUND(Profit_Margin_Percent, 2) AS Current_Margin,
    ROUND(Previous_Year_Margin, 2) AS Previous_Margin,
    ROUND(Profit_Margin_Percent - Previous_Year_Margin, 2) AS Margin_Change,
    CASE
        WHEN Profit_Margin_Percent > Previous_Year_Margin THEN 'Improved'
        WHEN Profit_Margin_Percent < Previous_Year_Margin THEN 'Declined'
        ELSE 'Unchanged'
    END AS Performance_Status
FROM Airline_Margin_Comparison
WHERE Previous_Year = Year - 1
ORDER BY Airline, Year;

-- 07. Airline-wise Year-over-Year Profit Margin Growth

WITH Airline_Margin_Comparison AS (
    SELECT
        Airline,
        Year,
        Profit_Margin_Percent,
        LAG(Profit_Margin_Percent) OVER (
            PARTITION BY Airline
            ORDER BY Year
        ) AS Previous_Year_Margin,
        LAG(Year) OVER (
            PARTITION BY Airline
            ORDER BY Year
        ) AS Previous_Year
    FROM airline_data
)
SELECT
    Airline,
    Year,
    ROUND(Previous_Year_Margin, 2) AS Previous_Margin,
    ROUND(Profit_Margin_Percent, 2) AS Current_Margin,
    ROUND(
        (Profit_Margin_Percent - Previous_Year_Margin) * 100.0 /
        NULLIF(ABS(Previous_Year_Margin), 0),
        2
    ) AS Margin_Growth_Percent
FROM Airline_Margin_Comparison
WHERE Previous_Year = Year - 1
ORDER BY Airline, Year;