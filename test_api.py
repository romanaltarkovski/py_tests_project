import requests

def test_api_status():
    r = requests.get("https://httpbin.org/status/200")
    assert r.status_code == 200

def test_get_headers():
    r = requests.get("https://httpbin.org/get")
    assert r.status_code == 200

def test_post_json():
    payload = {"name": "Иван", "phone": "+79269717906"}
    r = requests.post("https://httpbin.org/post", json=payload)
    assert r.status_code == 200
    assert r.json()["json"] == payload