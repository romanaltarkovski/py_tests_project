import json

import requests

URL = "https://httpbin.org/post"

with open("POST_headers/headers.json") as f:
    headers = json.load(f)

def test_post_returns_headers():
    response = requests.post(URL, headers=headers)

    assert response.status_code == 200
    assert response.json()["headers"]["X-My-Header"] == headers["X-My-Header"]