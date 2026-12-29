import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

response = requests.get(f"{BASE_URL}/posts/1")

print(response.status_code)
responce = response.json()  # converts the JSON body to a dict
print(responce['title'])

response_2 = requests.get(f'{BASE_URL}/users')
responce_2 = response_2.json()
# print(responce_2)
for user in responce_2[:3]:
    print(user['name'])
    
# query parameters
response_3 = requests.get(f"{BASE_URL}/posts", params={"userId": 1})
print(len(response_3.json()))


new_post = {"title": "My test post", "body": "Hello API", "userId": 1}

response_4 = requests.post(f"{BASE_URL}/posts", json=new_post, timeout=10)
print(response_4.status_code)          # 201
print(response_4.json()["id"])         # 101

response = requests.get(f"{BASE_URL}/posts/101", timeout=10)
print(response_4.status_code)          # 404

import pytest
import requests


@pytest.fixture
def base_url():
    return "https://jsonplaceholder.typicode.com"


def test_get_post_returns_200(base_url):
    response = requests.get(f"{base_url}/posts/1", timeout=10)
    assert response.status_code == 200


def test_post_has_expected_keys(base_url):
    response = requests.get(f"{base_url}/posts/1", timeout=10)
    body = response.json()
    for key in ["userId", "id", "title", "body"]:
        assert key in body, f"Missing key: {key}"


def test_missing_post_returns_404(base_url):
    response = requests.get(f"{base_url}/posts/9999", timeout=10)
    assert response.status_code == 404
