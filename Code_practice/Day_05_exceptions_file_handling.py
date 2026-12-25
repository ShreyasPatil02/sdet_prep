# safe_divide(a, b): return the result, or None if b is 0 or if the inputs aren't numbers. Test (10, 2), (5, 0), ("a", 2).

def safe_divide(a,b):
    try:
        return a/b
    except (ZeroDivisionError, TypeError )as e: 
        print('Exception occured as : ',e)
        return None
    finally:
        print('Operation completed')
    
print(safe_divide(10, 2))   # Output: 5.0
print(safe_divide(5, 0))    # Output: None
print(safe_divide("a", 2))  # Output: None

# to_int(value): return an integer, or None if it can't be converted. Test "12", "abc", "", "3.5", None.

def to_int(val): 
    try:
        return int(val)
    except (ValueError, TypeError) as e:
        print(f'Exception occured as for "{val}": ',e)
        return None
    
print(to_int("12"))   # Output: 12
print(to_int("abc"))  # Output: None
print(to_int(""))     # Output: None
print(to_int("3.5"))  # Output: None
print(to_int(None)) 

# Write five lines like TC001,pass to results.txt, read the file back, build a list of the results, and count passes and fails using your summarize_results from Day 4.

def summarize_results(results):
    result_summary = {}
    for result in results:
        result_summary[result] = result_summary.get(result,0) + 1 
    return result_summary

lines = [
    "TC001,pass\n",
    "TC002,fail\n",
    "TC003,pass\n",
    "TC004,pass\n",
    "TC005,fail\n"
]

try:
    with open('results.txt','w') as w_file:
        w_file.writelines(lines)
except OSError as e:
    print(f"Error writing to file: {e}")
    
result_list = []

try:
    with open('results.txt','r') as r_file:
        for line in r_file:
            tc_status = line.strip().split(",")[1]
            result_list.append(tc_status)             
except (OSError, IndexError) as e:
    print("Something went wrong:", e)
    
summary = summarize_results(result_list)
print("Summary:", summary)

# Output : Summary: {'pass': 3, 'fail': 2}

# Save your Day 3 response dictionary to response.json with indent=2, read it back, and print the names of the active users. Then try opening missing.json and handle FileNotFoundError with a clear message.

import json

response = {
    "status_code": 200,
    "data": [
        {"id": 1, "name": "Asha", "active": True},
        {"id": 2, "name": "Rohan", "active": False},
        {"id": 3, "name": "Meera", "active": True},
    ],
}

with open("response.json", "w") as write_json_file:
    json.dump(response, write_json_file, indent=2)
print("Response successfully saved to response.json")

with open("response.json", "r") as read_json_file:
    loaded_response = json.load(read_json_file)
    
print("Active Users:")
for user in loaded_response["data"]:
    if user["active"] == True:
        print(user["name"])
        
try:
    with open("missing.json", "r") as file:
        missing_data = json.load(file)

except FileNotFoundError as e :
    print(f"{e} : Error: missing.json file does not exist.")

# Response successfully saved to response.json
# Active Users:
# [Errno 2] No such file or directory: 'missing.json' : Error: missing.json file does not exist.

# load_json_safe(path) returns the dictionary, or None if the file is missing or the contents are invalid JSON (json.JSONDecodeError). Test it with a file where you deliberately break the JSON.
import json

def load_json_safe(path):
    try: 
        with open(path,'r') as file:
            data = json.load(file)
            return data
        
    except FileNotFoundError as e:
        print(f"Error: File '{path}' not found.")
        return None
    except json.JSONDecodeError as json_error: 
        print(f"Error: File '{path}' contains invalid JSON.")
        return None
    
valid_data = {
    "status_code": 200,
    "data": [
        {"id": 1, "name": "Asha", "active": True},
        {"id": 2, "name": "Rohan", "active": False},
        {"id": 3, "name": "Meera", "active": True}
    ]
}

with open("responce.json", "w") as file :
    json.dump(valid_data, file, indent=2)
    
print("Test 1: Valid JSON")
result = load_json_safe("responce.json")
print(result)

print("\nTest 2: Missing JSON")
result = load_json_safe("missing.json")
print(result)

with open("broken.json", "w") as file:
    file.write('{"name": "Shreyas", "age": 25,}')

print("\nTest 3: Invalid JSON")
result = load_json_safe("broken.json")
print(result)
        
# Output : 
# Test 1: Valid JSON
# {'status_code': 200, 'data': [{'id': 1, 'name': 'Asha', 'active': True}, {'id': 2, 'name': 'Rohan', 'active': False}, {'id': 3, 'name': 'Meera', 'active': True}]}

# Test 2: Missing JSON
# Error: File 'missing.json' not found.
# None

# Test 3: Invalid JSON
# Error: File 'broken.json' contains invalid JSON.
# None