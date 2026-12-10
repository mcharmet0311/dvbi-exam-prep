import os
from datetime import datetime

import pandas as pd

# The file with one row per run of this script, in the folder data
runs_file = "data/runs.csv"

# The time of this run
now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Add this run to the earlier runs, if there are any
if os.path.exists(runs_file):
    runs = pd.read_csv(runs_file)
    runs = pd.concat([runs, pd.DataFrame({"run_time": [now]})], ignore_index=True)
else:
    runs = pd.DataFrame({"run_time": [now]})
runs.to_csv(runs_file, index=False)

# One line about this run
print(f"{now}: run {len(runs)}, first run at {runs['run_time'].iloc[0]}")
