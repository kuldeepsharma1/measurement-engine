
import math


def is_valid_reading(value: object) -> bool:
    """
    Determine whether a value is a valid finite
    integer or floating-point measurement.

    Booleans are explicitly rejected.
    """

    if isinstance(value, bool):
        return False

    if not isinstance(value, (int, float)):
        return False

    try:
        return math.isfinite(value)
    except (OverflowError, TypeError, ValueError):
        return False
