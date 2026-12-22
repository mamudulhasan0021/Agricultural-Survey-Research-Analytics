import argparse
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def main():
    parser = argparse.ArgumentParser(description="Agricultural survey exploratory analysis")
    parser.add_argument("--input", required=True, help="Path to Agricultural_Survey_Dataset.csv")
    parser.add_argument("--output", default="outputs", help="Folder for output tables and charts")
    args = parser.parse_args()

    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(args.input)

    # Basic validation
    assert df["household_id"].is_unique, "Duplicate household_id values found"
    assert not df.isna().any().any(), "Missing values found; inspect before analysis"
    assert np.allclose(df["revenue_bdt"] - df["production_cost_bdt"], df["profit_bdt"]), \
        "Profit does not equal revenue minus production cost"

    summary = pd.DataFrame({
        "metric": ["Survey records", "Revenue (BDT)", "Production cost (BDT)",
                   "Profit (BDT)", "Profit margin (%)", "Average yield (kg/decimal)",
                   "Total land (decimal)", "Average farmer age"],
        "value": [df.household_id.nunique(), df.revenue_bdt.sum(),
                  df.production_cost_bdt.sum(), df.profit_bdt.sum(),
                  df.profit_bdt.sum() / df.revenue_bdt.sum() * 100,
                  df.yield_kg_per_decimal.mean(), df.land_decimal.sum(),
                  df.farmer_age.mean()]
    })
    summary.to_csv(output / "kpi_summary.csv", index=False)

    for col, filename in [
        ("main_crop", "crop_summary.csv"),
        ("district", "district_summary.csv"),
        ("salinity_level", "salinity_summary.csv"),
        ("village", "village_summary.csv")
    ]:
        grouped = df.groupby(col).agg(
            farmers=("household_id", "nunique"),
            revenue_bdt=("revenue_bdt", "sum"),
            production_cost_bdt=("production_cost_bdt", "sum"),
            profit_bdt=("profit_bdt", "sum"),
            avg_yield_kg_per_decimal=("yield_kg_per_decimal", "mean")
        ).reset_index()
        grouped.to_csv(output / filename, index=False)

    adoption = df.groupby("received_training").agg(
        farmers=("household_id", "nunique"),
        adopters=("uses_salt_tolerant_variety", lambda x: (x == "Yes").sum())
    ).reset_index()
    adoption["adoption_rate_pct"] = adoption["adopters"] / adoption["farmers"] * 100
    adoption.to_csv(output / "training_adoption_summary.csv", index=False)

    sns.set_theme(style="whitegrid")
    crop_profit = df.groupby("main_crop", as_index=False)["profit_bdt"].sum().sort_values("profit_bdt", ascending=False)
    plt.figure(figsize=(9, 5))
    sns.barplot(data=crop_profit, x="profit_bdt", y="main_crop")
    plt.title("Total Profit by Main Crop")
    plt.xlabel("Profit (BDT)")
    plt.ylabel("Main crop")
    plt.tight_layout()
    plt.savefig(output / "crop_profit.png", dpi=180)
    plt.close()

    salinity_yield = df.groupby("salinity_level", as_index=False)["yield_kg_per_decimal"].mean()
    order = ["Low", "Medium", "High"]
    salinity_yield["salinity_level"] = pd.Categorical(salinity_yield["salinity_level"], order, ordered=True)
    salinity_yield = salinity_yield.sort_values("salinity_level")
    plt.figure(figsize=(8, 5))
    sns.barplot(data=salinity_yield, x="salinity_level", y="yield_kg_per_decimal")
    plt.title("Average Yield by Salinity Level")
    plt.xlabel("Salinity level")
    plt.ylabel("Average yield (kg per decimal)")
    plt.tight_layout()
    plt.savefig(output / "yield_by_salinity.png", dpi=180)
    plt.close()

    print("Analysis complete. Results saved to:", output.resolve())
    print(summary.to_string(index=False))

if __name__ == "__main__":
    main()
