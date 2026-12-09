import requests

# Эндпоинт /headers у httpbin.org возвращает нам наши же заголовки
# в формате JSON: {"headers": {...}}
URL = "https://httpbin.org/headers"


def test_custom_header_is_returned():
    """Проверяем, что сервер получил и вернул наш кастомный заголовок."""
    # Отправляем GET-запрос со своим заголовком X-My-Header
    headers = {"X-My-Header": "pytests-lesson", "Y-My-Header":"Jerry"}
    response = requests.get(URL, headers=headers)

    # Сервер обязан ответить успехом — иначе говорить о заголовках бессмысленно
    assert response.status_code == 200

    # httpbin возвращает JSON, в котором наши заголовки лежат в поле "headers"
    returned_headers = response.json()["headers"]

    # Главная проверка: наш заголовок доехал и сервер вернул его в ответе
    assert returned_headers["X-My-Header"] == "pytests-lesson"
    assert returned_headers["Y-My-Header"] == "Jerry"