
import math

from measurement_engine import (
    clean_measurements,
    clean_sensor_data,
)


# ---------------------------------------
# clean_measurements() tests
# ---------------------------------------

def test_clean_valid_measurements():
    readings = [10, 20.5, 30, 40.5]

    cleaned, rejected = clean_measurements(readings)

    assert cleaned == [10.0, 20.5, 30.0, 40.5]
    assert rejected == 0


def test_reject_none():
    readings = [10, None, 20]

    cleaned, rejected = clean_measurements(readings)

    assert cleaned == [10.0, 20.0]
    assert rejected == 1


def test_reject_strings():
    readings = [10, "offline", 20, "error"]

    cleaned, rejected = clean_measurements(readings)

    assert cleaned == [10.0, 20.0]
    assert rejected == 2


def test_reject_boolean_values():
    readings = [10, True, 20, False]

    cleaned, rejected = clean_measurements(readings)

    assert cleaned == [10.0, 20.0]
    assert rejected == 2


def test_reject_nan():
    readings = [10, float("nan"), 20]

    cleaned, rejected = clean_measurements(readings)

    assert cleaned == [10.0, 20.0]
    assert rejected == 1


def test_reject_infinity():
    readings = [
        10,
        float("inf"),
        20,
        float("-inf")
    ]

    cleaned, rejected = clean_measurements(readings)

    assert cleaned == [10.0, 20.0]
    assert rejected == 2


def test_empty_measurements():
    cleaned, rejected = clean_measurements([])

    assert cleaned == []
    assert rejected == 0


def test_all_invalid_measurements():
    readings = [None, "offline", True, float("nan")]

    cleaned, rejected = clean_measurements(readings)

    assert cleaned == []
    assert rejected == 4


def test_negative_measurements():
    readings = [-10, -20.5, -30]

    cleaned, rejected = clean_measurements(readings)

    assert cleaned == [-10.0, -20.5, -30.0]
    assert rejected == 0


def test_original_list_is_not_modified():
    readings = [10, None, 20, "offline"]

    original = readings.copy()

    clean_measurements(readings)

    assert readings == original


# ---------------------------------------
# clean_sensor_data() tests
# ---------------------------------------

def test_clean_multiple_sensors():

    raw_data = {
        "pump-A": [10, 20, None],
        "pump-B": [30, 40, "offline"],
        "pump-C": [50, 60]
    }

    cleaned, rejected = clean_sensor_data(raw_data)

    assert cleaned == {
        "pump-A": [10.0, 20.0],
        "pump-B": [30.0, 40.0],
        "pump-C": [50.0, 60.0]
    }

    assert rejected == {
        "pump-A": 1,
        "pump-B": 1,
        "pump-C": 0
    }


def test_empty_sensor():

    raw_data = {
        "pump-A": []
    }

    cleaned, rejected = clean_sensor_data(raw_data)

    assert cleaned == {"pump-A": []}
    assert rejected == {"pump-A": 0}


def test_preserve_original_dictionary():

    raw_data = {
        "pump-A": [10, None, 20],
        "pump-B": [30, "offline"]
    }

    original = {
        sensor: values.copy()
        for sensor, values in raw_data.items()
    }

    clean_sensor_data(raw_data)

    assert raw_data == original
