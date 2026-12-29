def is_palindrome(text):
    text = text.lower()
    return text == text[::-1]

def count_vowels(val):
    vowel_count = 0
    for char in val.lower():
        if char in 'aeiou':
            vowel_count += 1
    return vowel_count

def summarize_results(results):
    result_summary = {}
    for result in results:
        result_summary[result] = result_summary.get(result,0) + 1 
    return result_summary

def to_int(val): 
    try:
        return int(val)
    except (ValueError, TypeError) as e:
        print(f'Exception occured as for "{val}": ',e)
        return None
    
def calculate_pass_percentage(passed, total):
    if total == 0:
        raise ValueError("Total cannot be zero.")
    return round((passed / total) * 100, 2)

def summarize_results(results):
    summary = {}
    for r in results:
        summary[r] = summary.get(r, 0) + 1
    return summary

def pass_percentage(summary):
    total = sum(summary.values())
    if total == 0:
        return 0.0          # avoid dividing by zero
    return summary.get("pass", 0) / total * 100