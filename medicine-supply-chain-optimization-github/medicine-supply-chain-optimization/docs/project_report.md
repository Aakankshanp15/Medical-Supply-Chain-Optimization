# Project Report — Medicine Supply Chain Optimization

## 1. Objective
Explore the four fields supplied in the workbook: medicine, demand forecast, optimal stock level, and restocking strategy.

## 2. Source data profile
- Rows: 100,000
- Source columns: Drug, Demand_Forecast, Optimal_Stock_Level, Restocking_Strategy
- Distinct medicines: 4
- Distinct restocking strategies: 3
- Missing cells: 0
- Exact duplicate rows: 5

## 3. Analysis performed
The analysis calculates group-level counts and averages/minimums/maximums using the original values. It does not alter source rows. Duplicate rows are counted in the profile but are not removed.

## 4. Descriptive findings
- Average `Demand_Forecast`: 5,489.37
- Average `Optimal_Stock_Level`: 6,270.16
- Most frequent medicine in the dataset: Metformin (25,104 rows)
- Most frequent restocking strategy: Quarterly (33,523 rows)

These figures describe the supplied records only; they are not interpreted as actual demand over a defined time period or actual physical inventory.

## 5. Deliverables
- Python script: `src/analyze.py`
- SQL analysis: `sql/analysis_queries.sql`
- Power BI build guide: `docs/power_bi_guide.md`
- Generated aggregate tables and charts: `outputs/`

## 6. Limitations
There are no dates, sales transactions, actual on-hand quantities, suppliers, lead times, costs, expiry dates, or location fields. This project therefore does not claim seasonality, actual stockouts, supplier performance, cost savings, or operationally validated replenishment optimization.

## 7. Next data required for true optimization
To build a validated replenishment optimization model, request dated demand/sales, current stock, supplier lead time, order quantity, service-level target, expiry information, and purchase/holding costs. These fields are not present in this workbook and are not fabricated in this project.
