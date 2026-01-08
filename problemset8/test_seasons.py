import pytest
from datetime import date
from seasons import parse_date, minutes_since


def test_parse_date_valid():
    assert parse_date("1999-01-01") == date(1999, 1, 1)
    assert parse_date("2000-12-31") == date(2000, 12, 31)


def test_parse_date_invalid_format():
    with pytest.raises(ValueError):
        parse_date("1999/01/01")
    with pytest.raises(ValueError):
        parse_date("1999-1-01")      # not MM with 2 digits
    with pytest.raises(ValueError):
        parse_date("99-01-01")
    with pytest.raises(ValueError):
        parse_date("hello")


def test_parse_date_invalid_date():
    with pytest.raises(ValueError):
        parse_date("2023-02-29")     # not a leap year
    with pytest.raises(ValueError):
        parse_date("2022-13-01")     # month out of range
    with pytest.raises(ValueError):
        parse_date("2022-00-10")


def test_minutes_since():
    assert minutes_since(date(2000, 1, 1), date(2000, 1, 2)) == 1440
    assert minutes_since(date(2000, 1, 1), date(2000, 1, 1)) == 0
