import pytest
from um import count

from um import count


def test_single_word():
    assert count("um") == 1
    assert count("Um") == 1
    assert count("UM") == 1


def test_punctuation():
    assert count("um.") == 1
    assert count("um,") == 1
    assert count("um?") == 1
    assert count("hello, um!") == 1


def test_multiple():
    assert count("um um um") == 3


def test_not_substring():
    assert count("yummy") == 0



def test_boundaries():
    assert count("um!") == 1
   
