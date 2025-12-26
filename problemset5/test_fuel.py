import pytest

from fuel import convert,gauge

def test_convert_basic():
    assert convert("1/2") == 50
    assert convert("3/4") == 75

def test_convert_rounding():
    assert convert("2/3") == 67

def test_convert_errors():
    with pytest.raises(ValueError):
        convert("cat")
    with pytest.raises(ValueError):
        convert("3/2")
    with pytest.raises(ValueError):
        convert("-1/2")
    with pytest.raises(ZeroDivisionError):
        convert("1/0")

def test_gauge():
    assert gauge(0) == "E"
    assert gauge(1) == "E"
    assert gauge(99) == "F"
    assert gauge(100) == "F"
    assert gauge(50) == "50%"
