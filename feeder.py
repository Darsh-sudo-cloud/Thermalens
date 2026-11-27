import sys
import time

SOURCE = sys.argv[1] if len(sys.argv) > 1 else "sample_readings.txt"
FEED = "live_feed.txt"

with open(SOURCE, "r") as src, open(FEED, "w") as out:
    for line in src:
        out.write(line)
        out.flush()  # make the line visible to the reader immediately
        print(f"sent: {line.strip()}")
        time.sleep(1)
print("Feeder finished.")