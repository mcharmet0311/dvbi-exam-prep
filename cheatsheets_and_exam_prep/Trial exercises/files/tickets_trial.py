import os
from datetime import datetime

import pandas as pd

# The cinema this container counts for, from the environment variable CINEMA
cinema = os.environ.get("CINEMA", "unknown cinema")

# The log file, in the folder /data (a volume)
log_file = "/data/ticket_log.csv"

# Add this run to the earlier runs, if there are any
row = pd.DataFrame({"cinema": [cinema], "run_time": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")]})
if os.path.exists(log_file):
    log = pd.concat([pd.read_csv(log_file), row], ignore_index=True)
else:
    log = row
log.to_csv(log_file, index=False)

print(f"{cinema}: {len(log)} run(s) logged in {log_file}")
