
import math
import pytest

from measurement_engine import is_valid_reading


# 1. Valid integer measurements
def test_valid_integer():
    assert is_valid_reading(10)


# 2. Valid floating-point measurements
def test_valid_float():
    assert is_valid_reading(23.45)


# 3. Valid negative measurements
def test_valid_negative_number():
    assert is_valid_reading(-15.5)


# 4. Valid zero measurement
def test_valid_zero():
    assert is_valid_reading(0)


# 5. Reject Boolean True
def test_reject_boolean_true():
    assert not is_valid_reading(True)


# 6. Reject Boolean False
def test_reject_boolean_false():
    assert not is_valid_reading(False)


# 7. Reject None
def test_reject_none():
    assert not is_valid_reading(None)


# 8. Reject strings
def test_reject_string():
    assert not is_valid_reading("offline")


# 9. Reject numeric strings
def test_reject_numeric_string():
    assert not is_valid_reading("23.5")


# 10. Reject NaN
def test_reject_nan():
    assert not is_valid_reading(float("nan"))


# 11. Reject positive infinity
def test_reject_positive_infinity():
    assert not is_valid_reading(float("inf"))


# 12. Reject negative infinity
def test_reject_negative_infinity():
    assert not is_valid_reading(float("-inf"))


# 13. Reject lists
def test_reject_list():
    assert not is_valid_reading([10, 20])


# 14. Reject dictionaries
def test_reject_dictionary():
    assert not is_valid_reading({"value": 10})


# 15. Reject complex numbers
def test_reject_complex_number():
    assert not is_valid_reading(10 + 5j)


# 16. Reject unsupported objects
def test_reject_object():
    assert not is_valid_reading(object())


# 17. Reject extremely large integers if they
# cannot be represented as finite floats
def test_reject_extremely_large_integer():
    assert not is_valid_reading(10**10000)


# 18. Confirm ordinary finite values are accepted
@pytest.mark.parametrize(
    "value",
    [1, -1, 0, 10.5, -20.75, 1e100]
)
def test_valid_finite_values(value):
    assert is_valid_reading(value)
