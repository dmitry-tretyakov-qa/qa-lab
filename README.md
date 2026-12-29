# qa-lab

Локальная QA-песочница и основа для автоматизации тестирования на macOS.

## Структура проекта

- `assistant/` — тонкий OpenAI-compatible помощник и CLI.
- `config/` — профили моделей (`models.yaml`).
- `prompts/` — шаблоны промптов для генерации и разбора тестов.
- `specs/` — спецификации и описания API для генерации тестов.
- `tests/` — детерминированные автотесты (`pytest`, `httpx`).
- `artifacts/` — сохранённые ответы LLM (исключены из git).
- `docker-compose.yml` — локальная БД PostgreSQL 16 (`qa-postgres`).

## Подготовка

1. Скопируйте шаблон переменных окружения и заполните при необходимости:
   ```bash
   cp .env.example .env
   ```
2. Поднимите локальную БД PostgreSQL (OrbStack / Docker):
   ```bash
   docker compose up -d
   docker ps --filter name=qa-postgres
   ```

## Запуск автотестов и линтера

```bash
.venv/bin/pytest
.venv/bin/ruff check .
```

## Запуск QA-помощника

```bash
.venv/bin/python -m assistant.cli specs/example.md --prompt generate_test --profile cloud_openai
```
