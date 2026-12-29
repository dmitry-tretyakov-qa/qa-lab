> Демонстрационный пример результата работы `assistant/cli.py` по спецификации `specs/example.md`.

## Чек-лист проверок (`GET /posts/1`)

### Позитивные проверки
- Запрос `GET /posts/1` возвращает статус `200 OK` и заголовок `Content-Type: application/json`.
- В теле ответа присутствуют поля `userId` (int), `id` (int, равен `1`), `title` (непустая строка), `body` (непустая строка).

### Негативные проверки
- Запрос несуществующего ресурса `GET /posts/999999` возвращает статус `404 Not Found`.
- Неподдерживаемый HTTP-метод (например, `DELETE /posts/1` или `PATCH` с некорректным телом) обрабатывается предсказуемо без `500`.

### Граничные проверки
- Минимальный валидный идентификатор `GET /posts/1` возвращает корректный объект.
- Граничные значения `id=0` и `id=-1` возвращают `404 Not Found`.

## Пример сгенерированного автотеста

```python
"""Автотест для GET /posts/1 по спецификации specs/example.md."""

import httpx


def test_get_post_by_id() -> None:
    """Проверяет статус, схему и значения полей поста id=1."""
    response = httpx.get("https://jsonplaceholder.typicode.com/posts/1", timeout=10.0)

    assert response.status_code == 200
    assert "application/json" in response.headers.get("content-type", "")

    data = response.json()
    assert isinstance(data["userId"], int)
    assert data["id"] == 1
    assert isinstance(data["title"], str) and len(data["title"]) > 0
    assert isinstance(data["body"], str) and len(data["body"]) > 0
```
