# Airline Operations & Financial Performance Analytics
### Turning 24 Years of Airline Data into Business Insights

## 1. The Business Challenge

Airlines operate in a highly competitive, cost-intensive industry where profitability depends on managing expenses, generating revenue, maintaining passenger demand, and responding to changing market conditions.

However, examining financial and operational performance across multiple airlines and decades can make it difficult to identify:

- Which airlines consistently generate higher profits?
- Which airlines manage expenses more effectively?
- How do profitability and revenue change over time?
- Which historical periods experienced financial pressure or recovery?
- How can passenger activity be translated into better financial performance?

This project addresses these questions by analyzing U.S. airline industry data from 1995 to 2018, sourced from the MIT Airline Data Project (ADP).

## 2. Key Business Findings

The analysis covers 16 airlines across 24 years, with 384 airline-year records.

| Financial Indicator | Result |
|---|---:|
| Total Revenue | $2,795.37 billion |
| Total Expenses | $2,649.49 billion |
| Total Profit | $145.87 billion |
| Overall Profit Margin | 5.22% |
| Total Passengers | 13.71 billion |

### Finding 1 — Revenue Leaders Are Not the Only Profitability Leaders

Delta recorded the highest cumulative revenue and profit among the airlines analyzed. However, Allegiant achieved the highest average profit margin at 15.82%.

**Business implication:** Revenue scale and profitability are different performance measures. Management should evaluate both when benchmarking competitors and assessing business performance.

### Finding 2 — Consistent Profitability Matters

Southwest recorded profitable results in all 24 analyzed years, while Allegiant was profitable in all 15 years represented in the dataset.

**Business implication:** Consistent profitability provides a useful benchmark for investigating operating models, cost structures, and financial resilience.

### Finding 3 — Historical Downturns Reveal Financial Vulnerability

The analysis identified major industry loss periods in 2001 and 2008.

Industry profitability was particularly strong during 2015–2018, although the annual profit trend shows a decline from its 2015 peak.

**Business implication:** Historical performance can help management recognize periods of financial pressure, evaluate recovery patterns, and improve contingency planning.

### Finding 4 — Passenger Growth Must Be Evaluated Alongside Unit Economics

Revenue per passenger and expenses per passenger vary across airlines.

**Business implication:** Increasing passenger volume alone does not guarantee stronger profitability. Airlines should also evaluate how much revenue and expense are generated per passenger.

## 3. Strategic Business Recommendations

Based on the findings, airline management could consider the following actions:

| Business Area | Recommended Action | Expected Business Value |
|---|---|---|
| Cost Management | Compare expenses and expenses per passenger across airlines. | Identify potential cost inefficiencies. |
| Profitability | Benchmark profit margins against stronger-performing airlines. | Identify opportunities to improve margins. |
| Financial Risk | Monitor profit trends and historical downturns. | Improve financial planning and risk awareness. |
| Revenue Growth | Evaluate revenue and passenger trends together. | Support more informed revenue strategies. |
| Operational Performance | Compare passenger volumes with financial outcomes. | Understand the relationship between activity and financial performance. |
| Management Reporting | Use interactive dashboards for regular performance reviews. | Reduce repetitive manual reporting and simplify analysis. |

*These are potential business benefits and recommendations, not measured savings from a live airline deployment.*

## 4. How This Analysis Supports Better Business Decisions

The project brings together financial and operational information that can otherwise require separate analysis and reporting.

It provides management with the ability to:

- Compare financial performance across airlines.
- Identify high-revenue and high-profit businesses.
- Evaluate profitability beyond total revenue.
- Investigate historical industry downturns.
- Compare revenue and expenses per passenger.
- Explore performance by year, airline, and historical period.

The interactive Power BI dashboards make these comparisons easier to explore and communicate.

## 5. Interactive Power BI Dashboard

The report contains three pages:

**Page 1 — Airline Operations & Financial Performance Analytics**

Industry-level financial KPIs and yearly revenue, expenses, profit, passenger, and profit-margin trends.

**Page 2 — Airline Performance Analysis**

Airline comparisons covering revenue, profit, average profit margin, profitability, revenue growth, and per-passenger metrics.

**Page 3 — Historical & Trend Analysis**

Long-term financial and operational comparisons across five historical periods.

The report includes interactive dropdown slicers for year, airline, and historical period.


### Dashboard Preview

**Page 1 – Airline Operations & Financial Performance Analytics**

![Page 1 Dashboard](reports/dashboard_page1.png)

**Page 2 – Airline Performance Analysis**

![Page 2 Dashboard](reports/dashboard_page2.png)

**Page 3 – Historical & Trend Analysis**

![Page 3 Dashboard](reports/dashboard_page3.png)


## 6. Data Quality and Reliability

The prepared dataset contains 384 records:

- 315 records included in financial analysis.
- 69 records retained for review because of zero financial values.
- 16 distinct airlines.
- 24 years of coverage, from 1995 to 2018.

Passenger data availability was evaluated separately from financial data availability, so records were not incorrectly excluded from passenger analysis merely because financial values were unavailable.

## 7. Analytical Approach and Technologies

The analysis was conducted using:

- **Python:** Data inspection, cleaning, transformation, exploratory analysis, and visualization.
- **Pandas and NumPy:** Data manipulation and numerical calculations.
- **Matplotlib and Seaborn:** Analytical charts.
- **MySQL:** Business analysis, rankings, historical comparisons, and data quality validation.
- **Power BI and DAX:** Interactive dashboards, KPIs, and business performance measures.

The SQL work includes 47 analytical queries and validation checks.

## 8. Project Files

```text
Airline_Analytics_Project/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── python/
├── sql/
├── powerbi/
├── reports/
└── README.md
```

## 9. Conclusion

This analysis demonstrates how historical airline data can be transformed into useful business intelligence.

By examining profitability, expenses, revenue, passenger activity, and long-term industry trends, the project identifies performance differences, highlights periods of financial pressure, and provides recommendations for more informed business decisions.

The ultimate value is not simply reporting what happened, but helping decision-makers understand **why performance matters, where opportunities may exist, and what areas deserve further investigation.**

**Project Domain:** Airline Industry | Business Intelligence | Financial Analytics

**Technologies:** Python | SQL | MySQL | Power BI | DAX
