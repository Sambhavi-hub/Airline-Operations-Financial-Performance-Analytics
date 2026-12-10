USE airline_analytics;

-- =====================================================
-- AIRLINE OPERATIONS & FINANCIAL PERFORMANCE ANALYTICS
-- 02. AIRLINE PERFORMANCE ANALYSIS
-- =====================================================

-- 05. Average Annual Profit Margin by Airline
SELECT
    Airline,
    COUNT(*) AS Financial_Years,
    ROUND(AVG(Profit_Margin_Percent), 2) AS Average_Profit_Margin,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM airline_data
GROUP BY Airline
ORDER BY Average_Profit_Margin DESC;

-- 06. Airline Financial Stability Analysis
SELECT
    Airline,
    COUNT(*) AS Financial_Years,

    SUM(CASE
        WHEN Profit > 0 THEN 1
        ELSE 0
    END) AS Profitable_Years,

    SUM(CASE
        WHEN Profit < 0 THEN 1
        ELSE 0
    END) AS Loss_Making_Years,

    SUM(CASE
        WHEN Profit = 0 THEN 1
        ELSE 0
    END) AS Break_Even_Years,

    ROUND(
        SUM(CASE WHEN Profit > 0 THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Profitability_Percentage

FROM airline_data
GROUP BY Airline
ORDER BY Profitability_Percentage DESC;

-- 07. Profit per Passenger Analysis
SELECT
    Airline,
    COUNT(*) AS Financial_Years,
    SUM(Passengers) AS Total_Passengers,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND(
        SUM(Profit) / NULLIF(SUM(Passengers), 0),
        2
    ) AS Profit_Per_Passenger
FROM airline_data
WHERE Passengers > 0
GROUP BY Airline
ORDER BY Profit_Per_Passenger DESC;

-- 08. Revenue, Expenses and Profit per Passenger
SELECT
    Airline,
    ROUND(SUM(Revenue) / NULLIF(SUM(Passengers), 0), 2)
        AS Revenue_Per_Passenger,

    ROUND(SUM(Expenses) / NULLIF(SUM(Passengers), 0), 2)
        AS Expenses_Per_Passenger,

    ROUND(SUM(Profit) / NULLIF(SUM(Passengers), 0), 2)
        AS Profit_Per_Passenger

FROM airline_data
WHERE Passengers > 0
GROUP BY Airline
ORDER BY Profit_Per_Passenger DESC;

-- 09. Overall Airline Profit Margin
SELECT
    Airline,

    ROUND(SUM(Revenue), 2) AS Total_Revenue,

    ROUND(SUM(Profit), 2) AS Total_Profit,

    ROUND(
        SUM(Profit) * 100.0 / NULLIF(SUM(Revenue), 0),
        2
    ) AS Overall_Profit_Margin

FROM airline_data
GROUP BY Airline
ORDER BY Overall_Profit_Margin DESC;

-- 10. Airline-wise Expense Efficiency Analysis
SELECT
    Airline,
    ROUND(SUM(Revenue), 2) AS Total_Revenue,
    ROUND(SUM(Expenses), 2) AS Total_Expenses,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND(
        SUM(Expenses) * 100.0 /
        NULLIF(SUM(Revenue), 0),
        2
    ) AS Expense_To_Revenue_Percent,
    ROUND(
        SUM(Profit) * 100.0 /
        NULLIF(SUM(Revenue), 0),
        2
    ) AS Profit_Margin_Percent
FROM airline_data
GROUP BY Airline
ORDER BY Expense_To_Revenue_Percent ASC;