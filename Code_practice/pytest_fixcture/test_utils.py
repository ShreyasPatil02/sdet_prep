from utils import is_palindrome,count_vowels,summarize_results,to_int,calculate_pass_percentage,pass_percentage
import pytest

def test_is_palindrome_simple_case():
    assert is_palindrome("Shreyas") == False
    
def test_is_palindrome_edge_case():
    assert is_palindrome("") == True
    
def test_is_palindrome_complex():
    assert is_palindrome("23^&*") == False
    
def test_count_vowels_simple_case():
    assert count_vowels("sssdfghjkl") == 0
    
def test_count_vowels_edge_case():
    assert count_vowels("0o0o0o0oo00o0o") == 7
    
def test_summary_results_simple_case():
    assert summarize_results(["pass", "fail", "pass"]) == {'pass': 2, 'fail': 1}
    
def test_summary_result_edge_case():
    assert summarize_results([]) == {}
    
def test_to_int_fail():
    assert to_int('lk') == None
    
def test_to_int_pass():
    assert to_int("1234567") == 1234567
    
def test_calculate_pass_percentage_normal():
    assert calculate_pass_percentage(102, 120) == 85.0
    
def test_calculate_pass_percentage_zero_total():
    with pytest.raises(ValueError, match="Total cannot be zero"):
        calculate_pass_percentage(10, 0)
        
@pytest.mark.parametrize("text, expected",[
    ("Madam",True),
    ("", True),
    ("a",True),
    ("ab",False),
    ("234567",False),
])
def test_is_palindrome(text, expected):
    assert is_palindrome(text) is expected

@pytest.mark.parametrize("val,expected",[
    ("12", 12), 
    ("abc", None), 
    ("", None), 
    ("3.5", None), 
    (None, None), 
    (" 42 ", 42),
])
def test_fixture_to_int(val,expected):
    assert to_int(val) == expected
    
@pytest.fixture
def sample_results():
    return ["pass", "fail", "pass", "pass"]

def test_summary_counts(sample_results):
    assert summarize_results(sample_results) == {"pass": 3, "fail": 1}

def test_pass_percentage(sample_results):
    summary = summarize_results(sample_results)
    assert pass_percentage(summary) == 75.0