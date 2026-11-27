import sys
import numpy as np
from parser import read_readings

WINDOW = 5           # past readings used for rolling mean and spread
Z_LIMIT = 2.0        # how many standard deviations counts as unusual
MIN_STD = 0.5        # minimum spread, so tiny changes in flat data aren't flagged
ALERT_TEMP = 30.0    # same threshold as the Arduino LED
TREND_WINDOW = 6     # recent readings used for the trend line


def find_anomalies(temps):
    """Flag readings that sit far outside the recent rolling pattern."""
    flags = [False] * len(temps)
    for i in range(WINDOW, len(temps)):
        past = temps[i - WINDOW:i]
        mean = np.mean(past)
        std = max(np.std(past), MIN_STD)  # never let the spread drop below MIN_STD
        z = abs(temps[i] - mean) / std
        if z > Z_LIMIT:
            flags[i] = True
    return flags


def predict_threshold_crossing(temps):
    """Fit a straight line to recent readings and estimate when ALERT_TEMP is reached."""
    recent = temps[-TREND_WINDOW:]
    if len(recent) < 2:
        return "Not enough data for a trend."
    if recent[-1] >= ALERT_TEMP:
        return f"Already at or above {ALERT_TEMP} C."

    x = np.arange(len(recent))
    slope, intercept = np.polyfit(x, recent, 1)
    if slope <= 0:
        return "No rising trend toward the alert threshold."

    steps_to_alert = (ALERT_TEMP - intercept) / slope
    readings_ahead = steps_to_alert - (len(recent) - 1)
    return (f"Trend ({slope:+.2f} C per reading) suggests reaching "
            f"{ALERT_TEMP} C in about {readings_ahead:.1f} readings.")


def main():
    if len(sys.argv) != 2:
        print("Usage: python analysis.py sample_readings.txt")
        sys.exit(1)

    readings = list(read_readings(sys.argv[1]))
    temps = [t for t, _ in readings]
    flags = find_anomalies(temps)

    print("\nIdx  Temp     Notes")
    for i, (t, raw) in enumerate(readings):
        notes = []
        if t > ALERT_TEMP:
            notes.append("ALERT")
        if flags[i]:
            notes.append("ANOMALY")
        print(f"{i:3d}  {t:6.1f}  {', '.join(notes)}")

    print("\n" + predict_threshold_crossing(temps))


if __name__ == "__main__":
    main()