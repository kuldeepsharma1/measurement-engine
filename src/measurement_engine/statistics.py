import math
from .validation import is_valid_reading
from collections.abc import Sequence


def _require_values(values: Sequence[float]) -> None:

    if not values:
        raise ValueError("At least one measurement is required.")

    for value in values:

        if isinstance(value, bool):
            raise ValueError("Booleans are not valid measurements.")

        if not isinstance(value, (int, float)):
            raise ValueError("Measurements must be numeric.")

        try:
            if not math.isfinite(value):
                raise ValueError("Measurements must be finite.")

        except OverflowError:
            raise ValueError("Measurement is too large.")


def calculate_mean(values: Sequence[float]) -> float:
    _require_values(values)

    return math.fsum(values) / len(values)


def calculate_median(values: Sequence[float]) -> float:
    _require_values(values)

    ordered = sorted(values)
    n = len(ordered)
    middle = n // 2

    if n % 2 == 1:
        return float(ordered[middle])

    return math.fsum(
        [ordered[middle - 1], ordered[middle]]
    ) / 2


def calculate_population_variance(
    values: Sequence[float],
) -> float:
    _require_values(values)

    mean = calculate_mean(values)

    squared_deviations = (
        (value - mean) ** 2
        for value in values
    )

    return math.fsum(squared_deviations) / len(values)


def calculate_sample_variance(
    values: Sequence[float],
) -> float:
    _require_values(values)

    if len(values) < 2:
        raise ValueError(
            "Sample variance requires at least two measurements."
        )

    mean = calculate_mean(values)

    squared_deviations = (
        (value - mean) ** 2
        for value in values
    )

    return math.fsum(squared_deviations) / (len(values) - 1)


def calculate_standard_deviation(
    values: Sequence[float],
) -> float:
    variance = calculate_population_variance(values)

    return math.sqrt(variance)


def calculate_rms(values: Sequence[float]) -> float:
    _require_values(values)

    mean_square = math.fsum(
        value * value
        for value in values
    ) / len(values)

    return math.sqrt(mean_square)


def calculate_weighted_average(
    values: Sequence[float],
    weights: Sequence[float],
) -> float:

    if len(values) != len(weights):
        raise ValueError("Values and weights must have equal lengths.")

    if not values:
        raise ValueError("At least one value is required.")

    for value in values:
        if (
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or not math.isfinite(value)
        ):
            raise ValueError("Invalid measurement.")

    for weight in weights:
        if (
            isinstance(weight, bool)
            or not isinstance(weight, (int, float))
            or not math.isfinite(weight)
            or weight < 0
        ):
            raise ValueError("Weights must be finite and non-negative.")

    total_weight = math.fsum(weights)

    if total_weight == 0:
        raise ValueError("Total weight cannot be zero.")

    numerator = math.fsum(
        value * weight
        for value, weight in zip(values, weights)
    )

    return numerator / total_weight




def calculate_welford(
    values,
) -> dict[str, float | int]:

    count = 0
    mean = 0.0
    m2 = 0.0

    for value in values:

        if (
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or not math.isfinite(value)
        ):
            raise ValueError("Invalid measurement.")

        count += 1

        delta = value - mean

        mean += delta / count

        delta2 = value - mean

        m2 += delta * delta2

    if count == 0:
        return {
            "count": 0,
            "mean": float("nan"),
            "variance_population": float("nan"),
            "variance_sample": float("nan"),
        }

    return {
        "count": count,
        "mean": mean,
        "variance_population": m2 / count,
        "variance_sample": m2 / (count - 1)
        if count > 1 else float("nan"),
    }



def stream_sensor_analysis(readings):

    count = 0
    mean = 0.0
    m2 = 0.0
    rejected = 0

    for value in readings:

        if not is_valid_reading(value):
            rejected += 1
            continue

        value = float(value)

        count += 1

        delta = value - mean

        mean += delta / count

        delta2 = value - mean

        m2 += delta * delta2

    return {
        "count": count,
        "rejected": rejected,
        "mean": mean if count else None,
        "variance_population": m2 / count if count else None,
        "variance_sample": (
            m2 / (count - 1) if count > 1 else None
        ),
    }
