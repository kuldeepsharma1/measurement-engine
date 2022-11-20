import pytest

from measurement_engine import analyze_sensor_data


# =======================================
# COMPLETE PIPELINE TESTS
# =======================================

def test_complete_sensor_analysis():

    raw_data = {
        "pump-A": [
            23.1, 23.4, 23.0, 23.2, 23.3, 24.8,
            None, float("nan"), "offline", True
        ],

        "pump-B": [
            18.7, 18.9, 19.0, 18.8, 18.9, 18.8, 18.9
        ],

        "pump-C": [
            101.2, 100.8, 101.1, 100.9, 101.0,
            None, float("inf")
        ],

        "pump-D": [0.0, 0.0, 0.0, 0.0],

        "pump-E": []
    }

    result = analyze_sensor_data(raw_data)

    assert len(result) == 5

    # Pump A
    pump_a = result["pump-A"]

    assert pump_a["count"] == 6
    assert pump_a["rejected"] == 4

    assert pump_a["mean"] == pytest.approx(23.4666666667)
    assert pump_a["median"] == pytest.approx(23.25)

    # Correct values for the six valid Pump-A readings
    assert pump_a["variance_population"] == pytest.approx(
        0.3722222222
    )

    assert pump_a["standard_deviation"] == pytest.approx(
        0.6101001739
    )

    assert pump_a["status"] == "OK"

    # Pump B
    pump_b = result["pump-B"]

    assert pump_b["count"] == 7
    assert pump_b["rejected"] == 0

    assert pump_b["mean"] == pytest.approx(18.8571428571)
    assert pump_b["median"] == pytest.approx(18.9)

    # Pump C
    pump_c = result["pump-C"]

    assert pump_c["count"] == 5
    assert pump_c["rejected"] == 2

    assert pump_c["mean"] == pytest.approx(101.0)

    # Pump D
    pump_d = result["pump-D"]

    assert pump_d["count"] == 4
    assert pump_d["mean"] == 0
    assert pump_d["variance_population"] == 0
    assert pump_d["standard_deviation"] == 0

    # Pump E
    pump_e = result["pump-E"]

    assert pump_e["count"] == 0
    assert pump_e["rejected"] == 0
    assert pump_e["mean"] is None
    assert pump_e["median"] is None
    assert pump_e["status"] == "NO_VALID_DATA"


# =======================================
# EMPTY INPUT TESTS
# =======================================

def test_empty_dictionary():

    result = analyze_sensor_data({})

    assert result == {}


def test_sensor_with_empty_measurements():

    result = analyze_sensor_data({
        "pump-A": []
    })

    assert result["pump-A"]["count"] == 0
    assert result["pump-A"]["mean"] is None
    assert result["pump-A"]["status"] == "NO_VALID_DATA"


# =======================================
# SINGLE MEASUREMENT TESTS
# =======================================

def test_single_valid_measurement():

    result = analyze_sensor_data({
        "pump-A": [25]
    })

    pump = result["pump-A"]

    assert pump["count"] == 1
    assert pump["mean"] == 25
    assert pump["median"] == 25
    assert pump["variance_population"] == 0
    assert pump["variance_sample"] is None
    assert pump["standard_deviation"] == 0
    assert pump["rms"] == 25


# =======================================
# ALL INVALID MEASUREMENTS
# =======================================

def test_all_invalid_measurements():

    result = analyze_sensor_data({
        "pump-A": [
            None,
            "offline",
            True,
            float("nan"),
            float("inf")
        ]
    })

    pump = result["pump-A"]

    assert pump["count"] == 0
    assert pump["rejected"] == 5
    assert pump["mean"] is None
    assert pump["status"] == "NO_VALID_DATA"


# =======================================
# NEGATIVE MEASUREMENTS
# =======================================

def test_negative_measurements():

    result = analyze_sensor_data({
        "pump-A": [-10, -20, -30]
    })

    pump = result["pump-A"]

    assert pump["count"] == 3
    assert pump["mean"] == -20
    assert pump["median"] == -20


# =======================================
# IDENTICAL MEASUREMENTS
# =======================================

def test_identical_measurements():

    result = analyze_sensor_data({
        "pump-A": [50, 50, 50, 50]
    })

    pump = result["pump-A"]

    assert pump["mean"] == 50
    assert pump["variance_population"] == 0
    assert pump["standard_deviation"] == 0
    assert pump["anomalies"] == []


# =======================================
# ORIGINAL DATA PRESERVATION
# =======================================

def test_original_data_is_preserved():

    original = {
        "pump-A": [10, 20, None, "offline"],
        "pump-B": [30, 40, float("nan")]
    }

    snapshot = {
        sensor: values.copy()
        for sensor, values in original.items()
    }

    analyze_sensor_data(original)

    assert original == snapshot


# =======================================
# REPORT STRUCTURE
# =======================================

def test_report_contains_required_fields():

    result = analyze_sensor_data({
        "pump-A": [10, 20, 30]
    })

    required_fields = {
        "count",
        "rejected",
        "mean",
        "median",
        "variance_population",
        "variance_sample",
        "standard_deviation",
        "rms",
        "anomalies",
        "status"
    }

    assert set(result["pump-A"].keys()) == required_fields


# =======================================
# MULTIPLE SENSOR INDEPENDENCE
# =======================================

def test_sensors_are_analyzed_independently():

    result = analyze_sensor_data({
        "pump-A": [10, 20, 30],
        "pump-B": [100, 200, 300]
    })

    assert result["pump-A"]["mean"] == 20
    assert result["pump-B"]["mean"] == 200

    assert result["pump-A"]["count"] == 3
    assert result["pump-B"]["count"] == 3
