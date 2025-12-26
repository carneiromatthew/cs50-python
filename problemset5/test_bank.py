import pytest

from bank import value

def test_hello():
    assert value("hello") == 0

def test_hello_phrase():
    assert value("hello, mateus") == 0

def test_case():
    assert value("HELLO") == 0

def test_h():
    assert value("hi") == 20

def test_non():
    assert value("greetings") == 100

