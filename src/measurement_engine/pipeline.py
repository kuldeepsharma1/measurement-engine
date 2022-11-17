
from collections.abc import Mapping, Sequence
from typing import Any

from .cleaning import clean_sensor_data
from .statistics import (
    calculate_mean,
    calculate_median,
    calculate_population_variance,
    calculate_sample_variance,
    calculate_standard_deviation,
    calculate_rms,
)
from .anomaly import detect_anomalies


def analyze_sensor_data(
    raw_measurements: Mapping[str, Sequence[Any]],
) -> dict[str, dict[str, Any]]:

    cleaned_data, rejected_counts = clean_sensor_data(
        raw_measurements
    )

    report = {}

    for sensor, readings in cleaned_data.items():

        count = len(readings)

        if count == 0:
            report[sensor] = {
                "count": 0,
                "rejected": rejected_counts[sensor],
                "mean": None,
                "median": None,
                "variance_population": None,
                "variance_sample": None,
                "standard_deviation": None,
                "rms": None,
                "anomalies": [],
                "status": "NO_VALID_DATA",
            }

            continue

        report[sensor] = {
            "count": count,
            "rejected": rejected_counts[sensor],

            "mean": calculate_mean(readings),

            "median": calculate_median(readings),

            "variance_population":
                calculate_population_variance(readings),

            "variance_sample":
                calculate_sample_variance(readings)
                if count >= 2 else None,

            "standard_deviation":
                calculate_standard_deviation(readings),

            "rms": calculate_rms(readings),

            "anomalies": detect_anomalies(readings),

            "status": "OK",
        }

    return report
