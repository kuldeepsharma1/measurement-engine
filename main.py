
from pprint import pprint

from measurement_engine import analyze_sensor_data


raw_measurements = {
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


report = analyze_sensor_data(raw_measurements)

print("\nENGINEERING MEASUREMENT REPORT")
print("=" * 60)

pprint(report, sort_dicts=False)
