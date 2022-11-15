
from collections.abc import Sequence

from .statistics import (
    calculate_mean,
    calculate_standard_deviation,
)


def detect_anomalies(
    values: Sequence[float],
    threshold: float = 2.0,
) -> list[float]:

    if threshold <= 0:
        raise ValueError("Threshold must be positive.")

    if not values:
        return []

    mean = calculate_mean(values)
    standard_deviation = calculate_standard_deviation(values)

    # Identical measurements have zero spread.
    if standard_deviation == 0:
        return []

    return [
        value
        for value in values
        if abs((value - mean) / standard_deviation) > threshold
    ]


def calculate_moving_average(
    values: Sequence[float],
    window_size: int,
) -> list[float]:

    if window_size <= 0:
        raise ValueError("Window size must be positive.")

    if window_size > len(values):
        return []

    if any(
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        for value in values
    ):
        raise ValueError("Measurements must be numeric.")

    result = []

    window_sum = sum(values[:window_size])

    result.append(window_sum / window_size)

    for index in range(window_size, len(values)):
        window_sum += values[index]
        window_sum -= values[index - window_size]

        result.append(window_sum / window_size)

    return result
