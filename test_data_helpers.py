from data_helpers import *

def test_average():
    assert calculate_average([10, 20, 30]) == 20

def test_maximum():
    assert find_maximum([5, 10, 15]) == 15

def test_minimum():
    assert find_minimum([5, 10, 15]) == 5

def test_duplicates():
    assert remove_duplicates([1, 2, 2, 3]) == [1, 2, 3]
def test_average_with_negative_numbers():
    assert calculate_average([-10, 0, 10]) == 0

def test_maximum_with_negative_numbers():
    assert find_maximum([-5, -10, -2]) == -2