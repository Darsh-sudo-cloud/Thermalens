import os
import sys
import time
from parser import parse_line
from analysis import find_anomalies, ALERT_TEMP

FEED = sys.argv[1] if len(sys.argv) > 1 else "live_feed.txt"
temps = []

print(f"Waiting for {FEED}. Start feeder.py if this doesn't move.")
while not os.path.exists(FEED):
    time.sleep(0.5)

print(f"Following {FEED}. Press Ctrl+C to stop.\n")
with open(FEED, "r") as f:
    while True:
        line = f.readline()
        if not line:
            time.sleep(0.2)  # no new data yet, check again shortly
            continue
        if not line.strip():
            continue
        reading = parse_line(line)
        if reading is None:
            print(f"skipped: {line.strip()!r}")
            continue
        temp, raw = reading
        temps.append(temp)
        anomaly = find_anomalies(temps)[-1]
        notes = []
        if temp > ALERT_TEMP:
            notes.append("ALERT")
        if anomaly:
            notes.append("ANOMALY")
        print(f"{len(temps) - 1:3d}  {temp:6.1f} C  {', '.join(notes)}")