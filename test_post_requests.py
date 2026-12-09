import json

import requests

URL = "https://httpbin.org/post"

with open("POST_headers/header_001.json") as f:
    headers = json.load(f)

def test_post_returns_headers():
    response = requests.post(URL, headers=headers)

    assert response.status_code == 200
    assert response.json()["headers"]["X-My-Header"] == headers["X-My-Header"]

with open("POST_bodies/body_001.json") as f:
    body = json.load(f)

def test_post_returns_body():
    response = requests.post(URL, json=body)

    assert response.status_code == 200
    assert response.json()["json"] == body
    assert response.json()["json"]["name"] == "Ромик"
    assert response.json()["json"]["role"] == "Тестировщик"
    assert response.json()["json"]["guid"] == "311024781", f"Значение АЙДИ {response.json()['json']['guid']} в ответе не совпадает с ожидаемым"     