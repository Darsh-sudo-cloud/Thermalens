import sys
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from parser import read_readings
from analysis import find_anomalies, ALERT_TEMP

FRAME_MS = 700  # time between readings in the replay


def main():
    if len(sys.argv) != 2:
        print("Usage: python dashboard.py sample_readings.txt")
        sys.exit(1)

    temps = [t for t, _ in read_readings(sys.argv[1])]
    if not temps:
        print("No valid readings to plot.")
        sys.exit(1)
    flags = find_anomalies(temps)

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.set_title("Sensor Dashboard (replay)")
    ax.set_xlabel("Reading")
    ax.set_ylabel("Temperature (C)")
    ax.set_xlim(0, len(temps) - 1)
    ax.set_ylim(min(temps) - 2, max(max(temps), ALERT_TEMP) + 2)
    ax.grid(alpha=0.3)

    ax.axhline(ALERT_TEMP, color="black", linestyle="--", label=f"Alert {ALERT_TEMP} C")
    line, = ax.plot([], [], marker="o", color="#B91C1C", label="Temperature")
    anomaly_dots = ax.scatter([], [], color="black", s=90, zorder=3, label="Anomaly")
    ax.legend(loc="upper left")

    status = ax.text(0.98, 0.95, "", transform=ax.transAxes,
                     ha="right", va="top", fontsize=12, fontweight="bold")

    xs, ys = [], []

    def update(frame):
        xs.append(frame)
        ys.append(temps[frame])
        line.set_data(xs, ys)

        bad = [(x, temps[x]) for x in xs if flags[x]]
        anomaly_dots.set_offsets(bad if bad else np.empty((0, 2)))

        if flags[frame]:
            status.set_text("ANOMALY")
            status.set_color("black")
        elif temps[frame] > ALERT_TEMP:
            status.set_text("ALERT")
            status.set_color("#B91C1C")
        else:
            status.set_text("Normal")
            status.set_color("green")

        return line, anomaly_dots, status

    anim = FuncAnimation(fig, update, frames=len(temps),
                         interval=FRAME_MS, repeat=False)
    plt.show()


if __name__ == "__main__":
    main()