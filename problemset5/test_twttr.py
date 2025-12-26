import pytest

from twttr import shorten
def test_basic():
    assert shorten("Twitter") == "Twttr"

def test_uppercase():
    assert shorten("TWITTER") == "TWTTR"

def test_numbers():
    assert shorten("CS50") == "CS50"

def test_punctuation():
    assert shorten("Hello, world!") == "Hll, wrld!"

