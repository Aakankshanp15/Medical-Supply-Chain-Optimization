# Medicine Supply Chain Optimization — Data Analysis

## Project overview
This project analyzes the supplied pharmaceutical workbook using only the fields present in the dataset. The goal is to describe forecast demand, optimal stock levels, medicine mix, and restocking strategy distribution.

## Dataset used
File: `data/Pharmaceutical Supply Chain Optimization.xlsx`

The workbook contains:
- **100,000 rows**
- **4 original columns:** `Drug`, `Demand_Forecast`, `Optimal_Stock_Level`, `Restocking_Strategy`
- **4 distinct medicine names**
- **3 restocking strategy values**
- **0 missing cells**
- **5 exact duplicate rows**

The source workbook is included unchanged in this repository. The analysis script reads it and writes separate aggregate summaries and charts. It does not edit, clean, deduplicate, or overwrite the source data.

## Project questions
1. How many records are present for each medicine?
2. What are the average, minimum, and maximum demand forecast values by medicine?
3. How do average forecast demand and optimal stock level compare by medicine?
4. How many records are associated with each restocking strategy?
5. How do the forecast and stock-level averages vary by strategy?
6. How many rows have optimal stock below, equal to, or above forecast demand?

## Tools
- Python: pandas and matplotlib
- SQL: analysis queries in `sql/analysis_queries.sql`
- Power BI: dashboard build instructions in `docs/power_bi_guide.md`
- Excel: original workbook

## Repository structure
```text
medicine-supply-chain-optimization/
├── data/
│   └── Pharmaceutical Supply Chain Optimization.xlsx
├── docs/
│   ├── project_report.md
│   └── power_bi_guide.md
├── outputs/
│   ├── charts/
│   ├── dataset_profile.json
│   ├── summary_by_drug.csv
│   └── summary_by_restocking_strategy.csv
├── sql/
│   └── analysis_queries.sql
├── src/
│   └── analyze.py
├── .gitignore
└── requirements.txt
```

## Run the Python analysis
Python 3.10 or newer is recommended.

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install packages:
```bash
pip install -r requirements.txt
```

Run from the repository root:
```bash
python src/analyze.py
```

The script writes summary CSV files, a dataset profile JSON, and charts under `outputs/`. The original Excel workbook remains unchanged.

## SQL
Import the four source columns into a SQL table named `medicine_supply_chain`, keeping the original column names. Run `sql/analysis_queries.sql`. SQL syntax may need small adjustments for your database.

## Power BI
Follow `docs/power_bi_guide.md`. Import the original Excel workbook and build the visuals using its four columns. No fabricated dates, suppliers, inventory transactions, prices, or lead times are used.

## Data limitations — read before interpreting
The workbook does not provide dates, actual stock on hand, sales transactions, supplier information, lead times, costs, expiry dates, warehouse/location details, or forecast accuracy. As a result, this dataset alone cannot support:
- time-based trends or seasonality analysis;
- actual stockout or overstock claims;
- supplier performance analysis;
- financial savings or holding-cost calculations;
- statistically grounded safety stock, reorder point, or order quantity optimization.

A comparison such as `Optimal_Stock_Level < Demand_Forecast` only identifies rows where the provided optimal-stock value is lower than the provided forecast value. It does not prove a stockout. The meaning, unit, and grain of each row should be confirmed with the dataset publisher.

## Dataset attribution and license
Before making this repository public, add the original Kaggle dataset URL, creator attribution, and license. Confirm the license permits redistribution of the workbook. If not, remove the Excel file from the public repository and provide the Kaggle source link instead.
