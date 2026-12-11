"""Make the two CSVs for the Dash exercises (FitHub fitness centres, 2025).

Deterministic (fixed seed): the answers in tools/docs_src/dash_ex quote numbers from it.
Run: uv run tools/make_dash_exercise_data.py
"""

from pathlib import Path

import numpy as np
import pandas as pd

OUT = Path(__file__).resolve().parents[1] / "cheatsheets_and_exam_prep" / "Q4 Dash dashboard" / "exercise_data"
rng = np.random.default_rng(2026)

centers = pd.DataFrame({
    "center_id": ["C1", "C2", "C3", "C4", "C5", "C6", "C7"],
    "center_name": ["Aarhus Harbour", "Aarhus North", "Odense City", "Aalborg Centre",
                    "Vejle Fjord", "Esbjerg West", "Randers Mill"],
    "city": ["Aarhus", "Aarhus", "Odense", "Aalborg", "Vejle", "Esbjerg", "Randers"],
    "region": ["Central", "Central", "South", "North", "South", "South", "Central"],
    "format": ["Premium", "Basic", "Premium", "Basic", "Studio", "Basic", "Studio"],
    "opened_year": [2018, 2021, 2019, 2020, 2023, 2022, 2024],
})
# C8 opened in 2025 and is not registered in centers.csv yet: a left merge must keep it
size = {"C1": 520, "C2": 310, "C3": 450, "C4": 280, "C5": 150, "C6": 240, "C7": 130, "C8": 180}
price = {"C1": 95, "C2": 60, "C3": 90, "C4": 58, "C5": 120, "C6": 55, "C7": 115, "C8": 65}

dates = pd.date_range("2025-01-01", "2025-12-31", freq="D")
month_factor = {1: 1.30, 2: 1.20, 3: 1.10, 4: 1.0, 5: 0.95, 6: 0.80, 7: 0.65,
                8: 0.80, 9: 1.05, 10: 1.05, 11: 1.0, 12: 0.85}
weekday_factor = [1.10, 1.08, 1.05, 1.05, 0.90, 0.75, 0.80]
rows = []
for d in dates:
    for cid, base in size.items():
        if cid == "C8" and d < pd.Timestamp("2025-03-01"):
            continue                                      # C8 opened on 1 March
        campaign = rng.choice(["No campaign", "Student", "Summer"], p=[0.75, 0.15, 0.10])
        if campaign == "Summer" and d.month not in (6, 7, 8):
            campaign = "No campaign"
        lift = {"No campaign": 1.0, "Student": 1.08, "Summer": 1.15}[campaign]
        mean = base * month_factor[d.month] * weekday_factor[d.weekday()] * lift
        visits = int(rng.poisson(mean))
        new_members = int(rng.poisson(mean * 0.012 * (1.6 if campaign != "No campaign" else 1)))
        cancellations = int(rng.poisson(mean * 0.009 * (1.4 if d.month in (6, 7) else 1)))
        session = round(float(rng.normal(62 if cid in ("C5", "C7") else 54, 6)), 1)
        revenue = round(visits * price[cid] * float(rng.normal(1, 0.05)), 0)
        rows.append([d.date().isoformat(), cid, visits, new_members, cancellations,
                     session, revenue, campaign])

visits = pd.DataFrame(rows, columns=["date", "center_id", "visits", "new_members",
                                     "cancellations", "avg_session_min", "revenue_dkk",
                                     "campaign"])
OUT.mkdir(parents=True, exist_ok=True)
visits.to_csv(OUT / "visits.csv", index=False)
centers.to_csv(OUT / "centers.csv", index=False)
print(len(visits), "visit rows;", len(centers), "centers ->", OUT)
