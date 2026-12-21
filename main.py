LINE = "Sorry I'm late — the reindeer unionised, demanded oat-milk breaks, and Rudolph's nose got flagged as an unregistered drone."

import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
