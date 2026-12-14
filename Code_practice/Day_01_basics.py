# Demo 
print("Hello World!") 

# Store your name, your years of experience, and your target role in three variables. Print one sentence using an f-string.
name,YOE,target = "Shreyas",3,"SDET"
print(f'Hello recruiter, My name is {name} having {YOE} year of experience and targeting {target} role')

# Create one variable of each type (int, float, str, bool) and print the type of each.
test_count = 4
response_time = 10.5
browser_name = 'chrome'
is_ready = True
print(type(test_count),type(response_time),type(browser_name),type(is_ready))

# A test suite has 120 tests. 18 failed. Calculate and print the pass count and the pass percentage.
tc = 120
f_tc = 18
print(f'Count of pass is {tc-f_tc} and Pass percentage is {100-(f_tc/tc)*100}')

# Convert 250 minutes into hours and remaining minutes (use // and %). Expected output: 4 hours 10 minutes.
minutes = 250
hours = minutes//60
rem_minutes = minutes%60
print(f'{minutes} minute is equal to {hours} hours {rem_minutes} minutes')

# Swap the values of two variables a = 5 and b = 9 so that a is 9 and b is 5. Print both.
a,b = 5,9 
a,b = b,a
print(a,b)

# In Python, a, b = b, a is safe because the entire right-hand side (b, a) is evaluated and packed into a temporary tuple in memory before any assignments happen on the left-hand side. This prevents the original value of a from being overwritten before b gets a chance to read it.

# How Python Executes It Under the Hood

# When Python runs a, b = b, a, it breaks the operation into two distinct steps:
# 1. Tuple Packing (Right Side): Python looks up the current values of b and a and bundles them together into a single, temporary tuple (b, a).
# 2. Tuple Unpacking (Left Side): Python unpacks that temporary tuple and assigns the first item to a and the second item to b.
# python
# a = 10
# b = 20

# # Step 1: Python evaluates (b, a) -> creates temporary tuple (20, 10)
# # Step 2: Python unpacks (20, 10) into a and b -> a = 20, b = 10
# a, b = b, a
# Use code with caution.

# Why Separate Lines Fail

# If you write the swap across two separate lines without a temporary variable, a gets overwritten immediately, and its original value is lost:
# python
# a = 10
# b = 20

# a = b  # 'a' becomes 20; the original 10 is gone!
# b = a  # 'b' becomes 20 (reads the new value of 'a')