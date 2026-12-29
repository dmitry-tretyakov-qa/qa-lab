"""Базовые smoke-тесты API и доступности локальной PostgreSQL."""

import socket

import httpx


def test_jsonplaceholder_post_smoke() -> None:
    """Проверяет ответ учебного REST API GET /posts/1."""
    response = httpx.get("https://jsonplaceholder.typicode.com/posts/1", timeout=10.0)

    assert response.status_code == 200
    data = response.json()
    assert isinstance(data["userId"], int)
    assert data["id"] == 1
    assert isinstance(data["title"], str) and data["title"]
    assert isinstance(data["body"], str) and data["body"]


def test_postgres_port_reachable() -> None:
    """Проверяет, что локальный контейнер qa-postgres слушает порт 5432."""
    with socket.create_connection(("127.0.0.1", 5432), timeout=2.0):
        pass
