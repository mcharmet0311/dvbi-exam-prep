"""Step 1: load both CSVs, merge them, add margin. Run: uv run 01_data.py (just prints, no app)."""
import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[2] / "datasets"

ops = pd.read_csv(DATA_DIR / "site_ops.csv", parse_dates=["date"])
sites = pd.read_csv(DATA_DIR / "sites.csv")

# NEW: how="left" keeps every operations row. GG-09 is not in sites.csv; an inner merge would drop it.
df = ops.merge(sites, on="site_id", how="left")
df["site_name"] = df["site_name"].fillna("Unregistered (GG-09)")
df["region"] = df["region"].fillna("Unregistered")


# NEW: helper with type hints and a docstring (the assignment asks for both).
def add_margin(df: pd.DataFrame) -> pd.DataFrame:
    """Return a copy of df with margin_dkk (discharge revenue minus charging cost)."""
    return df.assign(margin_dkk=df["discharged_mwh"] * df["discharge_price_dkk_mwh"]
                     - df["charged_mwh"] * df["charge_price_dkk_mwh"])


df = add_margin(df)
# NEW: month number, needed later for the month slider.
df["month"] = df["date"].dt.month

if __name__ == "__main__":
    print(len(df), "rows (should be 2920)")
    print(df["region"].value_counts())
    print("Margin total:", round(df["margin_dkk"].sum()))
