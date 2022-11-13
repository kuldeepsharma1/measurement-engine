
from collections.abc import Mapping, Sequence
from typing import Any

from .validation import is_valid_reading


def clean_measurements(
    measurements: Sequence[Any],
) -> tuple[list[float], int]:
    """
    Extract valid measurements.

    Returns:
        (cleaned_measurements, rejected_count)
    """

    cleaned = [
        float(value)
        for value in measurements
        if is_valid_reading(value)
    ]

    rejected = len(measurements) - len(cleaned)

    return cleaned, rejected


def clean_sensor_data(
    raw_measurements: Mapping[str, Sequence[Any]],
) -> tuple[dict[str, list[float]], dict[str, int]]:
    """
    Clean all sensors without modifying the original input.

    Returns:
        cleaned_data
        rejected_counts
    """

    cleaned_data = {
        sensor: clean_measurements(values)[0]
        for sensor, values in raw_measurements.items()
    }

    rejected_counts = {
        sensor: len(values) - len(cleaned_data[sensor])
        for sensor, values in raw_measurements.items()
    }

    return cleaned_data, rejected_counts
