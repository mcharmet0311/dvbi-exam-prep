"""Make the Kino Nord CSVs for the trial exercises (Q4): one row per day, cinema and genre in 2026.

    uv run tools/make_trial_data.py

K5 is left out of cinemas.csv on purpose (a left merge + fillna("Unknown") is needed).
"""
from pathlib import Path

import numpy as np
import pandas as pd

OUT = Path(__file__).resolve().parents[1] / "cheatsheets_and_exam_prep" / "Trial exercises" / "files"
rng = np.random.default_rng(2027)

cinemas = pd.DataFrame({
    "cinema_id": ["K1", "K2", "K3", "K4", "K5"],
    "cinema": ["Kino Nord Aarhus C", "Kino Nord Aarhus N", "Kino Nord Aalborg", "Kino Nord Odense", "Kino Nord Odense Syd"],
    "city": ["Aarhus", "Aarhus", "Aalborg", "Odense", "Odense"],
    "format": ["Premium", "Standard", "Standard", "Premium", "Standard"],
})
price = {"K1": 120, "K2": 95, "K3": 95, "K4": 115, "K5": 90}
size = {"K1": 1.3, "K2": 0.9, "K3": 1.0, "K4": 1.1, "K5": 0.7}
genres = {"Drama": 0.8, "Animation": 1.0, "Sci-fi": 1.2, "Comedy": 0.9}
capacity = 300

rows = []
for day in pd.date_range("2026-01-01", "2026-12-31", freq="D"):
    weekend = 1.5 if day.day_of_week >= 4 else 1.0  # Fri-Sun
    season = 1 + 0.25 * np.cos((day.day_of_year - 15) / 365 * 2 * np.pi)  # busier in winter
    for cid in cinemas["cinema_id"]:
        for genre, g in genres.items():
            expected = 70 * weekend * season * size[cid] * g
            tickets = int(min(capacity, rng.poisson(expected)))
            rows.append({"date": day.date().isoformat(), "cinema_id": cid, "genre": genre,
                         "tickets": tickets, "capacity": capacity, "revenue_dkk": tickets * price[cid]})

pd.DataFrame(rows).to_csv(OUT / "tickets.csv", index=False)
cinemas[cinemas["cinema_id"] != "K5"].to_csv(OUT / "cinemas.csv", index=False)
print(len(rows), "rows written to", OUT)
