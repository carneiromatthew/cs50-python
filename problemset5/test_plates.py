import pytest

from plates import is_valid

def test_length():
    assert is_valid("A") == False
    assert is_valid("ABCDEFG") == False
    assert is_valid("AB") == True
    assert is_valid("ABCDEF") == True


