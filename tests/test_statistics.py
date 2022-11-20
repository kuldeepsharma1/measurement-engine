
import math
import pytest

from measurement_engine.statistics import (
    calculate_mean,
    calculate_median,
    calculate_population_variance,
    calculate_sample_variance,
    calculate_standard_deviation,
    calculate_rms,
    calculate_weighted_average,
    calculate_welford,
    stream_sensor_analysis,
)


# =======================================
# MEAN TESTS
# =======================================

def test_mean():
    assert calculate_mean([10, 20, 30, 40, 50]) == 30


def test_mean_negative_numbers():
    assert calculate_mean([-10, -20, -30]) == -20


def test_mean_decimal_numbers():
    assert calculate_mean([1.5, 2.5, 3.5]) == 2.5


def test_mean_single_value():
    assert calculate_mean([25]) == 25


def test_mean_empty_list():
    with pytest.raises(ValueError):
        calculate_mean([])


# =======================================
# MEDIAN TESTS
# =======================================

def test_median_odd():
    assert calculate_median([10, 20, 30, 40, 50]) == 30


def test_median_even():
    assert calculate_median([10, 20, 30, 40]) == 25


def test_median_unsorted_values():
    assert calculate_median([50, 10, 40, 20, 30]) == 30


def test_median_single_value():
    assert calculate_median([100]) == 100


def test_median_empty_list():
    with pytest.raises(ValueError):
        calculate_median([])


# =======================================
# POPULATION VARIANCE TESTS
# =======================================

def test_population_variance():
    assert calculate_population_variance(
        [10, 20, 30, 40, 50]
    ) == 200


def test_population_variance_identical_values():
    assert calculate_population_variance(
        [10, 10, 10, 10]
    ) == 0


def test_population_variance_single_value():
    assert calculate_population_variance([10]) == 0


def test_population_variance_empty():
    with pytest.raises(ValueError):
        calculate_population_variance([])


# =======================================
# SAMPLE VARIANCE TESTS
# =======================================

def test_sample_variance():
    assert calculate_sample_variance(
        [10, 20, 30, 40, 50]
    ) == 250


def test_sample_variance_identical_values():
    assert calculate_sample_variance(
        [10, 10, 10]
    ) == 0


def test_sample_variance_single_value():
    with pytest.raises(ValueError):
        calculate_sample_variance([10])


def test_sample_variance_empty():
    with pytest.raises(ValueError):
        calculate_sample_variance([])


# =======================================
# STANDARD DEVIATION TESTS
# =======================================

def test_standard_deviation():
    assert calculate_standard_deviation(
        [10, 20, 30, 40, 50]
    ) == pytest.approx(14.1421356237)


def test_standard_deviation_identical_values():
    assert calculate_standard_deviation(
        [10, 10, 10]
    ) == 0


def test_standard_deviation_empty():
    with pytest.raises(ValueError):
        calculate_standard_deviation([])


# =======================================
# RMS TESTS
# =======================================

def test_rms():
    assert calculate_rms([3, 4]) == pytest.approx(3.5355339059)


def test_rms_negative_values():
    assert calculate_rms([-3, -4]) == pytest.approx(3.5355339059)


def test_rms_identical_values():
    assert calculate_rms([5, 5, 5]) == 5


def test_rms_empty():
    with pytest.raises(ValueError):
        calculate_rms([])


# =======================================
# INVALID INPUT TESTS
# =======================================

@pytest.mark.parametrize(
    "invalid_value",
    [
        True,
        False,
        None,
        "offline",
        float("nan"),
        float("inf"),
        float("-inf"),
        10 + 5j,
    ]
)
def test_mean_rejects_invalid_values(invalid_value):

    with pytest.raises((ValueError, TypeError)):
        calculate_mean([10, invalid_value, 20])


@pytest.mark.parametrize(
    "invalid_value",
    [
        True,
        None,
        "offline",
        float("nan"),
        float("inf"),
    ]
)
def test_rms_rejects_invalid_values(invalid_value):

    with pytest.raises((ValueError, TypeError)):
        calculate_rms([10, invalid_value, 20])


# =======================================
# WEIGHTED AVERAGE TESTS
# =======================================

def test_weighted_average():

    values = [20, 22, 25]
    weights = [0.9, 0.8, 0.5]

    result = calculate_weighted_average(values, weights)

    assert result == pytest.approx(21.8636363636)


def test_weighted_average_equal_weights():

    values = [10, 20, 30]
    weights = [1, 1, 1]

    assert calculate_weighted_average(
        values, weights
    ) == 20


def test_weighted_average_zero_weight():

    values = [10, 20, 30]
    weights = [0, 1, 0]

    assert calculate_weighted_average(
        values, weights
    ) == 20


def test_weighted_average_mismatched_lengths():

    with pytest.raises(ValueError):
        calculate_weighted_average(
            [10, 20],
            [1]
        )


def test_weighted_average_empty():

    with pytest.raises(ValueError):
        calculate_weighted_average([], [])


def test_weighted_average_all_zero_weights():

    with pytest.raises(ValueError):
        calculate_weighted_average(
            [10, 20],
            [0, 0]
        )


@pytest.mark.parametrize(
    "invalid_weight",
    [
        -1,
        True,
        float("nan"),
        float("inf"),
        "invalid"
    ]
)
def test_weighted_average_rejects_invalid_weights(invalid_weight):

    with pytest.raises(ValueError):
        calculate_weighted_average(
            [10, 20],
            [1, invalid_weight]
        )


# =======================================
# WELFORD ALGORITHM TESTS
# =======================================

def test_welford_basic():

    result = calculate_welford([10, 20, 30, 40, 50])

    assert result["count"] == 5
    assert result["mean"] == pytest.approx(30)
    assert result["variance_population"] == pytest.approx(200)
    assert result["variance_sample"] == pytest.approx(250)


def test_welford_identical_values():

    result = calculate_welford([10, 10, 10, 10])

    assert result["mean"] == 10
    assert result["variance_population"] == 0
    assert result["variance_sample"] == 0


def test_welford_empty():

    result = calculate_welford([])

    assert result["count"] == 0
    assert math.isnan(result["mean"])
    assert math.isnan(result["variance_population"])
    assert math.isnan(result["variance_sample"])


def test_welford_single_value():

    result = calculate_welford([100])

    assert result["count"] == 1
    assert result["mean"] == 100
    assert result["variance_population"] == 0
    assert math.isnan(result["variance_sample"])


def test_welford_large_measurements():

    values = [
        10**12 + 1,
        10**12 + 2,
        10**12 + 3,
        10**12 + 4,
        10**12 + 5
    ]

    result = calculate_welford(values)

    assert result["mean"] == pytest.approx(10**12 + 3)
    assert result["variance_population"] == pytest.approx(2)


def test_welford_accepts_generator():

    values = (x for x in [10, 20, 30, 40, 50])

    result = calculate_welford(values)

    assert result["count"] == 5
    assert result["mean"] == pytest.approx(30)
    assert result["variance_population"] == pytest.approx(200)


def test_welford_rejects_invalid_value():

    with pytest.raises(ValueError):
        calculate_welford([10, 20, float("nan")])


# =======================================
# STREAMING TESTS
# =======================================

def test_stream_basic():

    readings = iter([10, 20, 30, 40, 50])

    result = stream_sensor_analysis(readings)

    assert result["count"] == 5
    assert result["rejected"] == 0
    assert result["mean"] == pytest.approx(30)
    assert result["variance_population"] == pytest.approx(200)
    assert result["variance_sample"] == pytest.approx(250)


def test_stream_rejects_invalid_measurements():

    readings = iter([
        10,
        None,
        20,
        "offline",
        float("nan"),
        float("inf"),
        True
    ])

    result = stream_sensor_analysis(readings)

    assert result["count"] == 2
    assert result["rejected"] == 5
    assert result["mean"] == pytest.approx(15)
    assert result["variance_population"] == pytest.approx(25)


def test_stream_empty_generator():

    result = stream_sensor_analysis(iter([]))

    assert result["count"] == 0
    assert result["rejected"] == 0
    assert result["mean"] is None
    assert result["variance_population"] is None
    assert result["variance_sample"] is None


def test_stream_single_measurement():

    result = stream_sensor_analysis(iter([50]))

    assert result["count"] == 1
    assert result["mean"] == 50
    assert result["variance_population"] == 0
    assert result["variance_sample"] is None


def test_stream_large_dataset():

    readings = (float(x) for x in range(1, 100001))

    result = stream_sensor_analysis(readings)

    assert result["count"] == 100000
    assert result["rejected"] == 0
    assert result["mean"] == pytest.approx(50000.5)
