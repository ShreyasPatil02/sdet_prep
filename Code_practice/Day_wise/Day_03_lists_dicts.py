# Given scores = [45, 78, 90, 62, 88, 71], print the highest score, the lowest score, the average, and how many scores are above 70. Do it once with a loop and once with max(), min(), and sum() to see the difference.

scores = [45, 78, 90, 62, 88, 71]
min_with_loop = scores[0]
max_with_loop = scores[0]
avg_with_loop = 0
count_above_70 = 0
for score in scores:
    if score < min_with_loop:
        min_with_loop = score
    elif score > max_with_loop:
        max_with_loop = score
    if score > 70:
        count_above_70 += 1
    avg_with_loop += score
avg_with_loop = avg_with_loop / len(scores)


print(f"Minimum scores are {min_with_loop}, maximum score are {max_with_loop}, Average scroe are {round(avg_with_loop,2)}, and count of scores above 70 is {count_above_70}")
print(f"Minimum scores are {min(scores)}, maximum score are {max(scores)}, sum of scroes are {sum(scores)}")

# Given names = ["alice", "bob", "carol"], create a new list with each name capitalized (hint: .capitalize()), using a loop and append.
names = ["alice", "bob", "carol"]
cap_names = []
for name in names:
    cap_names.append(name.capitalize())
    
print(cap_names)

# Create a dictionary for a test case with keys id, title, status, and duration_sec. Print each key and value using .items(), then change status to "failed", and add a new key defect_id.
test_case_detials = dict()
test_case_detials['id'] = 'tc_01'
test_case_detials['title'] = 'demo'
test_case_detials['status'] = 'pass'
test_case_detials['duration_sec'] = 5
for key, value in test_case_detials.items():
    print(test_case_detials.items())    
test_case_detials['status'] = 'failed'
test_case_detials['defect_id'] = 'bug_001'
print(test_case_detials.items())

# Given a mock API response: Print the status code, how many users are in data, and the names of only the active users.

response = {
    "status_code": 200,
    "data": [
        {"id": 1, "name": "Asha", "active": True},
        {"id": 2, "name": "Rohan", "active": False},
        {"id": 3, "name": "Meera", "active": True},
    ],
}

total_users = response['data']
print(f'status_Code is {response['status_code']},there are total {len(total_users)}')
for user in response['data']:
    if user['active'] == True:
        print(user['name'])
        
# Given words = ["test", "api", "test", "ui", "api", "test"], build a dictionary that counts how many times each word appears. Expected: {'test': 3, 'api': 2, 'ui': 1}. (Hint: loop through the list. If the word is already a key, add 1. Otherwise set it to 1.)

words = ["test", "api", "test", "ui", "api", "test"]

word_count = {}
for word in words: 
    if word in word_count:
        word_count[word] +=1
    else :
        word_count[word] = 1
print(word_count)

