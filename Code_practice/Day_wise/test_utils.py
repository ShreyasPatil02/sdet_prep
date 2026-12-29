from Code_practice.Day_wise.utils import is_palindrome
import pytest

def test_palindrome_true():
    assert is_palindrome("Madam") is True

def test_palindrome_false():
    assert is_palindrome("hello") is False
    
def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        1 / 0