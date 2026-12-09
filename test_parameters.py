import pytest
import requests

test_data = [
    (200, "https://httpbin.org/status/200"),
    (404, "https://httpbin.org/status/404"),
    (500, "https://httpbin.org/status/500"),
]

@pytest.mark.parametrize("expected_status, url", test_data)
def test_status_code(expected_status, url):
    r = requests.get(url)
    assert r.status_code == expected_status
    print(r.status_code)
    print(r.reason)

@pytest.mark.parametrize("code", [
    pytest.param(200, id="GET запрос должен вернуть статус 200, тогда тест УСПЕШНЫЙ"),
    pytest.param(404, id="Известный баг - возвращается статус 404", marks=pytest.mark.xfail),
])
def test_status(code):
    response = requests.get(f"https://httpbin.org/status/{code}")

    assert response.status_code == 200