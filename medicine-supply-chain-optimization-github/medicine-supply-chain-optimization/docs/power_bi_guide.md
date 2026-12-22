# Power BI Dashboard Guide

## Import the original data
1. Open Power BI Desktop.
2. Select **Get data → Excel workbook**.
3. Choose `data/Pharmaceutical Supply Chain Optimization.xlsx`.
4. Select `Sheet1` and load it.
5. Keep the four source fields and their values unchanged.
6. Set `Demand_Forecast` and `Optimal_Stock_Level` to Whole Number; set the other two fields to Text.

## Suggested report pages

### Page 1 — Dataset overview
- Card: record count.
- Card: distinct medicine count.
- Card: average `Demand_Forecast`.
- Card: average `Optimal_Stock_Level`.
- Bar chart: record count by `Drug`.
- Donut chart: record count by `Restocking_Strategy`.

### Page 2 — Medicine comparison
- Clustered column chart: average `Demand_Forecast` and average `Optimal_Stock_Level` by `Drug`.
- Table: `Drug`, record count, average demand, average optimal stock, minimum and maximum demand.
- Slicer: `Drug`.

### Page 3 — Restocking strategy
- Bar chart: record count by `Restocking_Strategy`.
- Clustered column chart: average forecast and average optimal stock by strategy.
- Matrix: `Drug` by `Restocking_Strategy`, with record count.

## Optional measures (calculated in the report; source rows are not modified)
```DAX
Total Records = COUNTROWS('Sheet1')

Medicine Count = DISTINCTCOUNT('Sheet1'[Drug])

Average Demand Forecast = AVERAGE('Sheet1'[Demand_Forecast])

Average Optimal Stock = AVERAGE('Sheet1'[Optimal_Stock_Level])
```

## Dashboard notes
- Label metrics as averages or record counts.
- Do not call `Optimal_Stock_Level` actual stock on hand; the workbook names it as an optimal stock level.
- Do not label any records as confirmed stockouts.
- Do not add supplier, date, price, lead-time, expiry, or actual-sales visuals because those fields are absent.
- Save your report as `medicine_supply_chain_dashboard.pbix` and add it to a `reports/` folder if you want to version it on GitHub.
