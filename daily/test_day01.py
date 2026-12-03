import pytest

from day01 import evens_squared


def test_evens_squared_normal():
    assert evens_squared([1, 2, 3, 4, 5, 6]) == [4, 16, 36]

def test_evens_squared_negative():
    assert evens_squared([-1, -2, -3, -4, -5, -6]) == [4, 16, 36]

def test_evens_squared_empty():
    assert evens_squared([]) == []

    

