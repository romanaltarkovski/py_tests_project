import pytest
import requests

URL_404 = "https://httpbin.org/status/404"
URL_500 = "https://httpbin.org/status/500"

def test_status_code_404():
    r = requests.get(URL_404)
    assert r.status_code == 404
    print(r.status_code)
    print(r.reason)

def test_status_code_500():
    r = requests.get(URL_500)
    assert r.status_code == 500
    print(r.status_code)
    print(r.reason)    