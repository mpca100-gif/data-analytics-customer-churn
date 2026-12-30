"""Customer churn analysis by Siddharth Singh Sengar.

Measures churn rate overall and by contract, payment method and tenure
band, compares churned vs retained customers, and saves summary tables
plus a churn-by-contract chart to the output folder.
"""
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "customers.csv"
OUTPUT_DIR = BASE_DIR / "output"


def load_and_clean(path: Path = DATA_FILE) -> pd.DataFrame:
    df = pd.read_csv(path)
    df = df.drop_duplicates(subset="customer_id")
    df["tenure_months"] = pd.to_numeric(df["tenure_months"], errors="coerce")
    df["monthly_charges"] = pd.to_numeric(df["monthly_charges"], errors="coerce")
    df = df.dropna(subset=["tenure_months", "monthly_charges", "churn"])
    df["churned"] = df["churn"].str.strip().str.title().eq("Yes")
    df["tenure_band"] = pd.cut(
        df["tenure_months"],
        bins=[-1, 12, 24, 48, float("inf")],
        labels=["0-12 months", "13-24 months", "25-48 months", "49+ months"],
    )
    return df


def churn_rate_by(df: pd.DataFrame, column: str) -> pd.DataFrame:
    table = df.groupby(column, observed=True).agg(customers=("churned", "size"), churned=("churned", "sum"))
    table["churn_rate_percent"] = (table["churned"] / table["customers"] * 100).round(1)
    return table.reset_index().sort_values("churn_rate_percent", ascending=False)


def main() -> None:
    df = load_and_clean()
    OUTPUT_DIR.mkdir(exist_ok=True)
    print("=== Customer Churn Insights ===")
    print(f"Customers analysed: {len(df)}")
    print(f"Churned customers : {int(df['churned'].sum())}")
    print(f"Overall churn rate: {df['churned'].mean() * 100:.1f}%")
    comparison = df.groupby("churn").agg(avg_tenure_months=("tenure_months", "mean"), avg_monthly_charges=("monthly_charges", "mean")).round(2)
    print("\n--- Churned vs retained ---")
    print(comparison.to_string())
    comparison.to_csv(OUTPUT_DIR / "churned_vs_retained.csv")
    for column in ["contract", "payment_method", "tenure_band", "gender"]:
        table = churn_rate_by(df, column)
        print(f"\n--- Churn rate by {column.replace('_', ' ')} ---")
        print(table.to_string(index=False))
        table.to_csv(OUTPUT_DIR / f"churn_by_{column}.csv", index=False)
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        table = churn_rate_by(df, "contract")
        plt.figure(figsize=(8, 5))
        plt.bar(table["contract"], table["churn_rate_percent"])
        plt.title("Churn Rate by Contract Type")
        plt.xlabel("Contract")
        plt.ylabel("Churn rate (%)")
        plt.tight_layout()
        plt.savefig(OUTPUT_DIR / "churn_by_contract.png", dpi=150)
        print(f"\nSaved tables and chart to {OUTPUT_DIR}")
    except ImportError:
        print("\nmatplotlib not installed; saved tables only.")


if __name__ == "__main__":
    main()
