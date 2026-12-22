-- SQL analysis using the ORIGINAL four source columns.
-- Import the workbook unchanged into a table named medicine_supply_chain.
-- No UPDATE, DELETE, or ALTER statements are used.

-- 1. Total source rows
SELECT COUNT(*) AS total_records
FROM medicine_supply_chain;

-- 2. Source column values / medicine list
SELECT DISTINCT Drug
FROM medicine_supply_chain
ORDER BY Drug;

-- 3. Number of records by medicine
SELECT Drug, COUNT(*) AS record_count
FROM medicine_supply_chain
GROUP BY Drug
ORDER BY record_count DESC;

-- 4. Average forecast and optimal stock by medicine
SELECT Drug,
       AVG(Demand_Forecast) AS average_demand_forecast,
       AVG(Optimal_Stock_Level) AS average_optimal_stock
FROM medicine_supply_chain
GROUP BY Drug
ORDER BY average_demand_forecast DESC;

-- 5. Minimum and maximum forecast by medicine
SELECT Drug,
       MIN(Demand_Forecast) AS minimum_demand_forecast,
       MAX(Demand_Forecast) AS maximum_demand_forecast
FROM medicine_supply_chain
GROUP BY Drug;

-- 6. Count by restocking strategy
SELECT Restocking_Strategy, COUNT(*) AS record_count
FROM medicine_supply_chain
GROUP BY Restocking_Strategy
ORDER BY record_count DESC;

-- 7. Average forecast and optimal stock by strategy
SELECT Restocking_Strategy,
       AVG(Demand_Forecast) AS average_demand_forecast,
       AVG(Optimal_Stock_Level) AS average_optimal_stock
FROM medicine_supply_chain
GROUP BY Restocking_Strategy;

-- 8. Medicine and strategy cross-tabulation
SELECT Drug, Restocking_Strategy, COUNT(*) AS record_count
FROM medicine_supply_chain
GROUP BY Drug, Restocking_Strategy
ORDER BY Drug, Restocking_Strategy;

-- 9. Records where optimal stock is below forecast (comparison only)
SELECT *
FROM medicine_supply_chain
WHERE Optimal_Stock_Level < Demand_Forecast;

-- 10. Records where optimal stock equals forecast
SELECT *
FROM medicine_supply_chain
WHERE Optimal_Stock_Level = Demand_Forecast;

-- 11. Records where optimal stock is above forecast
SELECT *
FROM medicine_supply_chain
WHERE Optimal_Stock_Level > Demand_Forecast;

-- 12. Exact duplicate combinations in the supplied fields
SELECT Drug, Demand_Forecast, Optimal_Stock_Level, Restocking_Strategy,
       COUNT(*) AS occurrences
FROM medicine_supply_chain
GROUP BY Drug, Demand_Forecast, Optimal_Stock_Level, Restocking_Strategy
HAVING COUNT(*) > 1;
