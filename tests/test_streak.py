import pytest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from streak import longest_positive_streak

def test_empty_list():
    """Test that an empty list returns a streak of 0."""
    assert longest_positive_streak([]) == 0

def test_example_case():
    """Test the example case from the problem description."""
    assert longest_positive_streak([2, 3, -1, 5, 6, 7, 0, 4]) == 3

def test_simple_streak():
    """Test a simple streak of positive numbers."""
    assert longest_positive_streak([1, 1, 1]) == 3

def test_multiple_streaks_longest_last():
    """Test when the longest streak is at the end."""
    assert longest_positive_streak([1, 2, -5, 4, 5, 6, 7]) == 4

def test_with_zero():
    """Test that zero breaks the streak."""
    assert longest_positive_streak([1, 2, 0, 3, 4]) == 2

def test_with_negative_numbers():
    """Test that negative numbers break the streak."""
    assert longest_positive_streak([1, 2, -1, 3, 4]) == 2

def test_all_negative():
    """Test a list with only negative numbers."""
    assert longest_positive_streak([-1, -2, -3]) == 0

def test_all_zeros():
    """Test a list with only zeros."""
    assert longest_positive_streak([0, 0, 0]) == 0

def test_single_positive_number():
    """Test a list with a single positive number."""
    assert longest_positive_streak([5]) == 1

def test_single_negative_number():
    """Test a list with a single negative number."""
    assert longest_positive_streak([-5]) == 0

def test_streak_at_the_beginning():
    """Test a streak at the very beginning of the list."""
    assert longest_positive_streak([5, 6, 7, -1, 2]) == 3

def test_no_positive_numbers():
    """Test a list with no positive numbers."""
    assert longest_positive_streak([-1, -5, 0, -10]) == 0