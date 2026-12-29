"""Базовые smoke-тесты API и доступности локальной PostgreSQL."""

import httpx
import psycopg


def test_jsonplaceholder_post_smoke() -> None:
    """Проверяет ответ учебного REST API GET /posts/1."""
    response = httpx.get("https://jsonplaceholder.typicode.com/posts/1", timeout=10.0)

    assert response.status_code == 200
    data = response.json()
    assert isinstance(data["userId"], int)
    assert data["id"] == 1
    assert isinstance(data["title"], str) and data["title"]
    assert isinstance(data["body"], str) and data["body"]


def test_postgres_select_one() -> None:
    """Проверяет подключение к локальной PostgreSQL и выполнение SELECT 1."""
    dsn = "postgresql://qa_user:qa_pass@127.0.0.1:5432/qa_db"
    with psycopg.connect(dsn, connect_timeout=2) as conn:
        row = conn.execute("SELECT 1;").fetchone()
    assert row == (1,)
