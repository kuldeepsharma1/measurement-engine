# Project — Engineering Measurement Analytics Engine

*A small Python project for my IoT semester work*

## About this project

For my IoT  project, I built a Python package that takes measurement values from different sensors and turns them into a simple engineering report. The idea is to start with the kind of readings an industrial system might collect from equipment such as pumps, check whether the readings are usable, and then calculate useful statistics.

I used sample sensor data in this version, so the project focuses on the **measurement-analysis part** of an IoT system. It does not connect to a physical sensor or an MQTT broker yet. It is a foundation that could be connected to a live IoT data source in a future version.

The project uses the Python standard library for its calculations. `pytest` is used only for development and testing. I have not used NumPy, Pandas, or SciPy.

## What the project can do

- Check whether a reading is a finite integer or floating-point number.
- Reject values such as `None`, text, Boolean values, `NaN`, and infinity.
- Clean readings for multiple sensors and count how many values were rejected.
- Calculate mean, median, population variance, sample variance, standard deviation, and RMS.
- Calculate a weighted average.
- Calculate statistics using Welford's online algorithm.
- Process a stream of readings without first storing the whole input in a list.
- Detect possible outliers using a z-score threshold.
- Calculate a moving average using a rolling window.
- Combine the cleaning and analysis steps into one sensor-analysis pipeline.
- Run automated tests for normal inputs, invalid inputs, and edge cases.

## Project structure

```text
measurement-engine/
│
├── main.py
├── pyproject.toml
├── README.md
│
├── src/
│   └── measurement_engine/
│       ├── __init__.py
│       ├── validation.py
│       ├── cleaning.py
│       ├── statistics.py
│       ├── anomaly.py
│       └── pipeline.py
│
└── tests/
    ├── test_validation.py
    ├── test_cleaning.py
    ├── test_statistics.py
    └── test_pipeline.py
```

## What each file does

| File | Purpose |
|---|---|
| `validation.py` | Checks whether a sensor reading is a valid finite number. |
| `cleaning.py` | Keeps valid readings, converts them to floats, and counts rejected values. |
| `statistics.py` | Contains the statistical functions, weighted average, Welford calculation, and streaming analysis. |
| `anomaly.py` | Contains z-score anomaly detection and moving-average calculation. |
| `pipeline.py` | Runs cleaning and statistical analysis for each sensor and builds the final report. |
| `__init__.py` | Makes the main package functions available for importing. |
| `main.py` | Runs the example data through the package and prints a report. |
| `tests/` | Contains automated tests for the project. |

## How the analysis works

The pipeline follows a simple order:

1. **Receive readings:** The program receives a dictionary where each key is a sensor name and each value is a sequence of readings.
2. **Validate and clean:** Invalid values are removed from the analysis, and the number of rejected values is recorded. The original input is left unchanged.
3. **Calculate statistics:** The program calculates the supported statistical values for each sensor.
4. **Check for anomalies:** The anomaly function checks whether any reading is unusually far from the mean based on the configured z-score threshold.
5. **Create a report:** Each sensor gets its own result dictionary. A sensor with no valid readings receives the status `NO_VALID_DATA`.

### A few formulas used

- **Mean:** sum of all readings divided by the number of readings.
- **Population variance:** average of the squared differences from the mean, using `n` as the divisor.
- **Sample variance:** sum of squared differences from the mean, using `n - 1` as the divisor.
- **Standard deviation:** square root of the population variance in this project.
- **RMS:** square root of the average of the squared readings.
- **Weighted average:** sum of each reading multiplied by its weight, divided by the total weight.

Welford's algorithm updates the count, mean, and variance as values arrive. This is useful when data is processed one reading at a time instead of loading a full dataset first.

The anomaly detector currently uses a z-score threshold of `2.0` by default. This is a basic statistical check, not a complete industrial fault-detection system. A real installation would need thresholds and behaviour checked against the equipment and its actual operating data.

## Example input

The example in `main.py` uses five imaginary pump sensors:

```python
raw_measurements = {
    "pump-A": [23.1, 23.4, 23.0, 23.2, 23.3, 24.8,
               None, float("nan"), "offline", True],
    "pump-B": [18.7, 18.9, 19.0, 18.8, 18.9, 18.8, 18.9],
    "pump-C": [101.2, 100.8, 101.1, 100.9, 101.0,
               None, float("inf")],
    "pump-D": [0.0, 0.0, 0.0, 0.0],
    "pump-E": [],
}
```

This gives the program a mix of ordinary readings, invalid values, zero readings, and an empty sensor. That helps demonstrate how the pipeline handles different situations.

## How to run it on Windows

Open Command Prompt or PowerShell in the project folder and run:

```bash
# Create a virtual environment
python -m venv .venv

# Activate it in Windows Command Prompt
.venv\Scripts\activate

# Install the package and development tools
python -m pip install -e ".[dev]"

# Run the example report
python main.py

# Run the automated tests
pytest -v
```

The editable install makes the package importable from the project environment while I am developing it. If the package import fails, first check that the folder is named `src/measurement_engine/`, that it contains `__init__.py`, and that the editable install completed in the same virtual environment used to run `main.py`.

## Example result

For the sample readings in `main.py`, the report includes results like these:

| Sensor | Valid readings | Rejected readings | Mean | Status |
|---|---:|---:|---:|---|
| pump-A | 6 | 4 | 23.4667 | `OK` |
| pump-B | 7 | 0 | 18.8571 | `OK` |
| pump-C | 5 | 2 | 101.0000 | `OK` |
| pump-D | 4 | 0 | 0.0000 | `OK` |
| pump-E | 0 | 0 | — | `NO_VALID_DATA` |

For pump-A, the sample report also identifies `24.8` as an anomaly using the default threshold. The full report printed by `main.py` includes more fields, such as median, both variance calculations, standard deviation, RMS, anomaly list, and status.

## Testing

I used `pytest` to check the project in smaller parts and as a complete pipeline. The tests cover valid and invalid values, empty inputs, negative readings, repeated values, multiple sensors, statistical calculations, streaming input, and preservation of the original data.

To run the tests at any time:

```bash
pytest -v
```

## Project timeline — 12 days


| Day | Date | Planned work |
|---:|---|---|
| 1 | 10 Nov 2022 | Finalise the project idea, goals, and list of features. |
| 2 | 11 Nov 2022 | Set up Python, the virtual environment, Git/project folder, and `pyproject.toml`. |
| 3 | 12 Nov 2022 | Added unit tests for measurement validation.structure. |
| 4 | 13 Nov 2022 | Implemented single-sensor and multiple-sensor data cleaning. |
| 5 | 14 Nov 2022 | Tested rejected values and verified input preservation. |
| 6 | 15 Nov 2022 | Implemented mean and median calculations. |
| 7 | 16 Nov 2022 | Implemented variance and standard deviation calculations. |
| 8 | 17 Nov 2022 | Developed the module coordinating validation, cleaning, and statistical calculations. |
| 9 | 18 Nov 2022 | Nothing recorded. |
| 10 | 19 Nov 2022 | Implemented RMS and weighted average calculations. |
| 11 | 20 Nov 2022 | Implemented Welford's online algorithm. |
| 12 | 21 Nov 2022 | Updated project documentation (README.md), including project features, module descriptions, usage instructions, and development timeline. |


## What I learned

While building this project, I got practical experience with Python packages, organising code into modules, input validation, exception handling, type hints, statistical formulas, generator-based processing, and automated testing. I also got to see why edge cases matter: a sensor can send an empty list, a text status such as `offline`, or a value such as `NaN`, and the program should handle those cases without breaking the whole report.

## Current limitations and possible next steps

This is a learning software project and a starting point, rather than a finished industrial monitoring product. At the moment:

- Sensor values are supplied as Python data; there is no direct hardware connection.
- MQTT/HTTP ingestion, a database, a dashboard, and live notifications are not included.
- The anomaly detector uses a simple z-score rule and would need validation with real equipment data.
- The streaming function calculates basic online statistics, while the main report pipeline analyses supplied sensor sequences.

For a future version, I would like to connect a real or simulated IoT sensor through MQTT, store timestamped readings, show the measurements on a dashboard, and add alerts when readings move outside equipment-specific limits.

---

**Project:** Engineering Measurement Analytics Engine 
**Area:** Python / IoT / Measurement Analytics  
**Testing framework:** pytest
**Main language:** Python