import pytest
from streak import longest_positive_streak

def test_empty_list():
    """Test that an empty list returns a streak of 0."""
    assert longest_positive_streak([]) == 0

def test_all_positive():
    """Test a simple case with all positive numbers."""
    assert longest_positive_streak([1, 2, 3, 4, 5]) == 5

def test_all_non_positive():
    """Test that a list with no positive numbers returns 0."""
    assert longest_positive_streak([-1, -2, 0, -5]) == 0

def test_single_streak():
    """Test a single streak surrounded by non-positive numbers."""
    assert longest_positive_streak([-1, 0, 1, 2, 3, 0, -5]) == 3

def test_multiple_streaks_longest_first():
    """Test with multiple streaks where the longest one is first."""
    assert longest_positive_streak([1, 2, 3, 4, -1, 5, 6, 0, 7]) == 4

def test_multiple_streaks_longest_last():
    """Test with multiple streaks where the longest one is at the end."""
    assert longest_positive_streak([1, 2, -1, 3, 4, 0, 5, 6, 7, 8]) == 4

def test_streaks_separated_by_zero():
    """Test streaks separated by zero."""
    assert longest_positive_streak([1, 0, 2, 3, 0, 4, 5, 6]) == 3

def test_streaks_separated_by_negative():
    """Test streaks separated by negative numbers."""
    assert longest_positive_streak([1, -5, 2, 3, -10, 4, 5, 6]) == 3

def test_list_with_only_zeros():
    """Test a list containing only zeros."""
    assert longest_positive_streak([0, 0, 0, 0]) == 0

def test_streak_at_the_beginning():
    """Test a streak that is at the very beginning of the list."""
    assert longest_positive_streak([1, 2, 3, -1, 0, -5]) == 3

def test_streak_at_the_end():
    """Test a streak that is at the very end of the list."""
    assert longest_positive_streak([-1, 0, -5, 1, 2, 3, 4]) == 4

def test_single_positive_number():
    """Test a list with just a single positive number."""
    assert longest_positive_streak([5]) == 1

def test_single_non_positive_number():
    """Test a list with just a single non-positive number."""
    assert longest_positive_streak([-5]) == 0
    assert longest_positive_streak([0]) == 0