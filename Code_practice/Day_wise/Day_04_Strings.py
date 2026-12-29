# calculate_pass_percentage(passed, total): returns the percentage rounded to 2 decimals. What should it do if total is 0? Decide, and handle it.

def calculate_pass_percentage(passed, total):
    if total == 0: 
        return None
    else : 
        return round((passed/total)*100,2)

result = calculate_pass_percentage(15, 117)
print(result)

# is_palindrome(text): returns True if the text reads the same backward (for example "madam", "level"). Then make it ignore case, so "Madam" also works.

def is_palindrome(val):
    val = val.lower()
    return val == val[::-1]
    
result = is_palindrome('Modam')
print(result)

# count_vowels(text): returns the number of vowels in the text.

def count_vowels(val):
    vowel_count = 0
    for char in val.lower():
        if char in 'aeiou':
            vowel_count += 1
    return vowel_count

print(count_vowels("Shreyas"))

# summarize_results(results): takes a list like ["pass", "fail", "pass"] and returns a dictionary such as {"pass": 2, "fail": 1}. Reuse your word-count idea from Day 3, and make it work for any values in the list.
results = ["pass", "fail", "pass"]
    
def summarize_results(results):
    result_summary = {}
    for result in results:
        result_summary[result] = result_summary.get(result,0) + 1 
    return result_summary

print(summarize_results(results))

# write reverse_words(sentence) so "test the api" becomes "api the test". Hint: split(), then reverse the list, then join().

def reverse_words(sentence):
    
    words = sentence.split(" ")          # ['test', 'the', 'api']
    reversed_words = words[::-1]      # ['api', 'the', 'test']
    return " ".join(reversed_words)   # 'api the test'

print(reverse_words("test the api"))

# Output : 
# 12.82
# False
# 2
# {'pass': 2, 'fail': 1}
# api the test