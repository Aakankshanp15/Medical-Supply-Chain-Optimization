"""Analyze the supplied workbook without changing its source data.

Run from the repository root:
    python src/analyze.py

The script reads the original workbook and writes separate summaries/charts to outputs/.
It does not overwrite, clean, deduplicate, or modify the workbook.
"""
from pathlib import Path
import json
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "Pharmaceutical Supply Chain Optimization.xlsx"
OUT = ROOT / "outputs"
CHARTS = OUT / "charts"
REQUIRED = ["Drug", "Demand_Forecast", "Optimal_Stock_Level", "Restocking_Strategy"]

def main():
    OUT.mkdir(exist_ok=True)
    CHARTS.mkdir(parents=True, exist_ok=True)

    # Read source exactly as supplied. No edits are applied to df.
    df = pd.read_excel(INPUT)
    missing_columns = [c for c in REQUIRED if c not in df.columns]
    if missing_columns:
        raise ValueError(f"Required source columns not found: {missing_columns}")

    profile = {
        "rows": int(len(df)),
        "columns": df.columns.tolist(),
        "missing_values_total": int(df.isna().sum().sum()),
        "exact_duplicate_rows": int(df.duplicated().sum()),
        "unique_drugs": int(df["Drug"].nunique()),
        "unique_restocking_strategies": int(df["Restocking_Strategy"].nunique()),
        "demand_forecast_mean": float(df["Demand_Forecast"].mean()),
        "demand_forecast_min": int(df["Demand_Forecast"].min()),
        "demand_forecast_max": int(df["Demand_Forecast"].max()),
        "optimal_stock_level_mean": float(df["Optimal_Stock_Level"].mean()),
        "optimal_stock_level_min": int(df["Optimal_Stock_Level"].min()),
        "optimal_stock_level_max": int(df["Optimal_Stock_Level"].max())
    }
    (OUT / "dataset_profile.json").write_text(json.dumps(profile, indent=2))

    by_drug = df.groupby("Drug", as_index=False).agg(
        Record_Count=("Drug", "size"),
        Average_Demand_Forecast=("Demand_Forecast", "mean"),
        Average_Optimal_Stock_Level=("Optimal_Stock_Level", "mean"),
        Minimum_Demand_Forecast=("Demand_Forecast", "min"),
        Maximum_Demand_Forecast=("Demand_Forecast", "max"),
        Minimum_Optimal_Stock_Level=("Optimal_Stock_Level", "min"),
        Maximum_Optimal_Stock_Level=("Optimal_Stock_Level", "max")
    )
    by_strategy = df.groupby("Restocking_Strategy", as_index=False).agg(
        Record_Count=("Drug", "size"),
        Average_Demand_Forecast=("Demand_Forecast", "mean"),
        Average_Optimal_Stock_Level=("Optimal_Stock_Level", "mean")
    )
    by_drug.to_csv(OUT / "summary_by_drug.csv", index=False)
    by_strategy.to_csv(OUT / "summary_by_restocking_strategy.csv", index=False)

    fig, ax = plt.subplots(figsize=(8, 5))
    by_drug.set_index("Drug")[["Average_Demand_Forecast", "Average_Optimal_Stock_Level"]].plot(kind="bar", ax=ax)
    ax.set_title("Average Demand Forecast and Optimal Stock by Drug")
    ax.set_ylabel("Average value in source data")
    ax.set_xlabel("Drug")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(CHARTS / "average_demand_and_stock_by_drug.png", dpi=160)
    plt.close()

    fig, ax = plt.subplots(figsize=(8, 5))
    by_strategy.set_index("Restocking_Strategy")["Record_Count"].plot(kind="bar", ax=ax)
    ax.set_title("Record Count by Restocking Strategy")
    ax.set_ylabel("Number of source records")
    ax.set_xlabel("Restocking strategy")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(CHARTS / "records_by_restocking_strategy.png", dpi=160)
    plt.close()

    fig, ax = plt.subplots(figsize=(8, 5))
    df["Demand_Forecast"].plot(kind="hist", bins=35, ax=ax)
    ax.set_title("Distribution of Demand Forecast Values")
    ax.set_xlabel("Demand_Forecast (source units)")
    ax.set_ylabel("Number of records")
    plt.tight_layout()
    plt.savefig(CHARTS / "demand_forecast_distribution.png", dpi=160)
    plt.close()

    print("Done. Original workbook was read only; summaries and charts are in outputs/.")

if __name__ == "__main__":
    main()
