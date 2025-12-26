import pytest

from bank import value

def test_hello():
    assert value("hello") == 0

def test_h():
    assert value("h") == 20

def test_non():
    assert value("greetings") == 100

