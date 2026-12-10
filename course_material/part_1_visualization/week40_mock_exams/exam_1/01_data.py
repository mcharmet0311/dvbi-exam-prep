"""Step 1: load both CSVs, merge them, add a helper. Run: uv run 01_data.py"""
import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[2] / "datasets"

# NEW: read the fact table (departures) and the lookup table (routes).
departures = pd.read_csv(DATA_DIR / "departures.csv", parse_dates=["date"])
routes = pd.read_csv(DATA_DIR / "routes.csv")

# NEW: how="left" keeps every departure row. Route R7 is missing from routes.csv;
# an inner merge would silently drop it. Then label the gaps as "Unknown".
df = departures.merge(routes, on="route_id", how="left")
df["operator"] = df["operator"].fillna("Unknown")
df["route_name"] = df["route_name"].fillna(df["route_id"])
df["vessel_class"] = df["vessel_class"].fillna("Unknown")
df["month"] = df["date"].dt.month  # month number 1-12, used by the slider filter


# NEW: the helper required by the assignment (ratio of sums, not mean of daily rates).
def cancellation_rate(data: pd.DataFrame) -> float:
    """Cancelled departures as a percentage of scheduled departures."""
    return data["cancelled"].sum() / data["scheduled"].sum() * 100


if __name__ == "__main__":
    print(len(df), "rows (expect 2555)")
    print(df["operator"].value_counts())
    print(f"Cancellation rate: {cancellation_rate(df):.1f} % (expect 2.8)")
