import os
from datetime import datetime

import pandas as pd

# The label of this site, from the environment variable SIM_LABEL
label = os.environ.get("SIM_LABEL", "no label")

# The file with one row per run of this script, in the folder logs
tally_file = "logs/tally.csv"

# The time of this run
now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Add this run to the earlier runs, if there are any
row = pd.DataFrame({"label": [label], "run_time": [now]})
if os.path.exists(tally_file):
    tally = pd.concat([pd.read_csv(tally_file), row], ignore_index=True)
else:
    tally = row
tally.to_csv(tally_file, index=False)

# One line about this run
print(f"[{label}] {now}: run {len(tally)} of this tally")
