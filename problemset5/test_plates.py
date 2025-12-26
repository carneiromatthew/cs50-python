import pytest

from plates import is_valid

def test_length():
    assert is_valid("A") == False
    assert is_valid("ABCDEFG") == False
    assert is_valid("AB") == True
    assert is_valid("ABCDEF") == True

def test_alphanumeric():
    assert is_valid("1A")==False
    assert is_valid("A1")==False

def test_alnum():
    assert is_valid("AB CD") == False
    assert is_valid("AB.CD") == False

def test_
