# Given response_time = 850 (milliseconds), print "Fast" if it's under 500, "Acceptable" if it's 500 to 1000, and "Slow" otherwise. Test it by changing the value to 300 and to 1500 as well.

response_time = 499

if response_time > 1000:
    print("Slow")
elif response_time >= 500 and response_time <= 1000 :
    print("Acceptable")
else:
    print("Fast")
    
# Print all even numbers from 1 to 20 using a loop and the % operator.
for i in range(1,21):
    if i%2==0: print(i)
    
# Calculate the sum of numbers from 1 to 100 using a loop. (Expected: 5050.)
addition = 0
for i in range(1,101):
    addition += i
print(addition)

# Given results = ["pass", "fail", "pass", "pass", "fail", "pass"], count how many passes and how many fails, then print both counts.
results = ["pass", "fail", "pass", "pass", "fail", "pass"]

count_pass, count_fail, count_skipped = 0,0,0

for result in results: 
    if result.lower() == "pass":
       count_pass += 1
    elif result.lower() == "fail":
       count_fail += 1
    elif result.lower() == "skipped":
       count_skipped += 1
    
    
print(f'Passed tc count is {count_pass} and failed tc count is {count_fail} and skipped couns is {count_skipped}') 

# FizzBuzz, a classic interview question: for numbers 1 to 20, print Fizz if divisible by 3, Buzz if divisible by 5, FizzBuzz if divisible by both, and the number itself otherwise. (Hint: check the "both" case first.)

for num in range(1,21):
    if num % 3 == 0 and num % 5 == 0:
        print('FizzBuzz')
    elif num % 3 == 0:
        print('Fizz')
    elif num % 5 == 0:
        print('Buzz')
    else:
        print(num)