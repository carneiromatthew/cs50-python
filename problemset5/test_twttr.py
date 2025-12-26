import pytest

from twttr import shorten
def test_basic():
    assert shorten("Twitter") == "Twttr"
