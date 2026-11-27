<p align="center">
  <img src="images/banner.svg" alt="ThermaLens banner" width="100%">
</p>

<h1 align="center">ThermaLens</h1>

<p align="center"><em>Watch a temperature sensor, catch the readings that don't belong, and get warned before it gets hot.</em></p>

<p align="center"><code>$ python analysis.py sample_readings.txt</code></p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue">
  <img src="https://img.shields.io/badge/Arduino-C%2B%2B-00979D">
  <img src="https://img.shields.io/badge/License-MIT-green">
  <img src="https://img.shields.io/badge/Status-Learning%20Project-orange">
</p>

<p align="center"><b>By Darsh Vora</b></p>

<p align="center"><b><a href="https://darsh-sudo-cloud.github.io/Thermalens/">Live demo</a></b></p>

<hr>

## Overview

ThermaLens follows a temperature reading from a simulated Arduino circuit to a live chart. It checks each reading, flags values that don't fit the recent pattern, and estimates when the temperature will cross a 30 °C alert level.

The project is built to show the full path a sensor's data takes: circuit, firmware, parsing, analysis, and display.

## Access it through

https://darsh-sudo-cloud.github.io/Thermalens/

## Features

- **Circuit and firmware:** a TMP36 sensor on an Arduino Uno, with an LED that lights above 30 °C
- **Input validation:** malformed lines, missing values, and impossible temperatures (outside -40 to 125 °C) are skipped and reported
- **Anomaly detection:** a rolling z-score over the last 5 readings flags sudden spikes
- **Trend prediction:** a straight-line fit estimates how many readings remain before 30 °C is reached
- **Live browser dashboard:** a simulated sensor streams readings, with a slider to set the temperature, spike and bad-line buttons, and a scrolling chart
- **Python dashboard:** replays saved readings as an animated chart with alert and anomaly markers
- **Live feed test:** a feeder writes readings to a file one per second, and the reader processes them as they arrive

## Project Structure

```
ThermaLens/
├── index.html           # Browser dashboard: same checks and chart, runs in any browser
├── sensor.ino           # Arduino sketch: reads TMP36, prints temp,raw, drives the LED
├── parser.py            # Validates each line and skips bad data
├── analysis.py          # Anomaly detection and threshold prediction
├── dashboard.py         # Animated chart of saved readings
├── feeder.py            # Writes readings to live_feed.txt, one per second
├── live.py              # Follows live_feed.txt and processes new readings
├── sample_readings.txt  # Test data, including deliberately bad lines
├── images/
│   ├── banner.svg       # Header banner
│   └── web-background.png  # Background for the browser dashboard
├── LICENSE
└── README.md
```

## How It Works

```
Tinkercad circuit → sensor.ino → temp,raw lines → parser.py → analysis.py → dashboard.py / live.py / index.html
```

1. The Arduino reads the sensor every second and prints `temperature,raw`.
2. `parser.py` checks the shape and range of each line.
3. `analysis.py` marks anomalies and estimates the time to the alert threshold.
4. `dashboard.py`, `live.py`, and `index.html` display the results.

The browser version applies the same rules as the Python code in JavaScript, so both show the same flags for the same data.

## Getting Started

**Browser dashboard (no install):** open `index.html` in any browser, or use the [live demo](https://darsh-sudo-cloud.github.io/Thermalens/).

**Python version**

**Requirements:** Python 3.10 or newer

```bash
pip install numpy matplotlib
```

**Check the data pipeline:**

```bash
python parser.py sample_readings.txt
python analysis.py sample_readings.txt
python dashboard.py sample_readings.txt
```

**Run the live feed** (two terminals, in this order):

```bash
python live.py       # terminal 1: waits for and follows live_feed.txt
python feeder.py     # terminal 2: writes sample readings, one per second
```

## Methods

- **Anomaly detection:** each reading is compared with the mean and standard deviation of the previous 5 readings. A reading more than 2 standard deviations away is flagged. A minimum spread (`MIN_STD = 0.5`) stops the detector from reacting to small changes in flat data.
- **Prediction:** a least-squares line is fitted to the last 6 readings. The estimate is only given when the trend is rising.

These are basic statistical methods, not trained machine learning models.

## Design

- Figma file: [add link]
- Circuit diagram: `images/circuit.svg` (add when exported)
- Dashboard mockup: `images/dashboard.png` (add when exported)

## Limitations

- The readings come from a Tinkercad simulation, not real hardware.
- The live Python test reads from a file, so the serial port path has not been run.
- The z-score detector needs about 5 readings before it can flag anything, and it can miss slow drifts.
- The trend prediction is a straight-line guess and gets less reliable with noisy data.
- With only a few sample datasets, the thresholds (2 standard deviations, 30 °C, `MIN_STD`) are chosen by hand, not tuned.

## Future Work

- Read from a real Arduino over serial
- Replace the z-score with Isolation Forest, and compare the two on the same data
- Record a short demo video
- Add automated tests for the parser and analysis functions

## What I Learned

- How analog sensor values become temperatures
- Why data needs validation before analysis
- How a simple statistical method can flag problems, and where it fails
- How to present a project's design and its limits clearly

## License

MIT. See [LICENSE](LICENSE).
