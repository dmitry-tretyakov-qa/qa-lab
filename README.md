## 🧪 qa-lab · Локальная QA-лаборатория

Локальная песочница для автоматизации рутинных QA-задач на macOS: генерация автотестов по спецификациям API, разбор логов падений `pytest`, а также проверка REST API и базы данных PostgreSQL. Проект построен на простом Python-коде без тяжёлых AI-фреймворков и легко переключается между облачными OpenAI-compatible API и локальными моделями.

[![CI](https://github.com/dmitry-tretyakov-qa/qa-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/dmitry-tretyakov-qa/qa-lab/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat&logo=python&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-9.2-0A9EDC?style=flat&logo=pytest&logoColor=white)
![httpx](https://img.shields.io/badge/httpx-0.29-4B8BBE?style=flat)
![psycopg](https://img.shields.io/badge/psycopg-3.3-336791?style=flat)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?style=flat&logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-OrbStack-2496ED?style=flat&logo=docker&logoColor=white)
![Ruff](https://img.shields.io/badge/Ruff-0.17-D7FF64?style=flat&logo=ruff&logoColor=black)
![LLM](https://img.shields.io/badge/LLM-OpenAI%20API%20%7C%20Ollama-10A37F?style=flat)

### Архитектура и структура

Разделение ролей: **Docker (OrbStack)** используется только для локальной БД PostgreSQL, а Python-помощник и автотесты работают нативно на macOS.

```text
qa-lab/
├── assistant/           # «Мозг»: OpenAI-compatible клиент (llm_client.py) и CLI (cli.py)
├── config/              # Профили моделей (models.yaml: cloud_openai, local_ollama)
├── prompts/             # Шаблоны промптов (generate_test.md, fix_failure.md)
├── specs/               # Спецификации API для генерации тестов (example.md)
├── examples/            # Примеры вывода QA-помощника (example_test_output.md)
├── sql/                 # Учебная схема БД (init.sql) и QA-шпаргалка (qa_queries.sql)
├── tests/api/           # «Руки»: детерминированные автотесты (test_smoke.py)
├── artifacts/           # Сохранённые ответы LLM (не коммитятся в git)
├── docker-compose.yml   # Локальный стенд PostgreSQL 16 Alpine (qa-postgres)
└── pyproject.toml       # Зависимости и настройки pytest / ruff
```

### Что уже реализовано

| Компонент | Возможности |
| --- | --- |
| **Smoke-тесты** (`tests/api/test_smoke.py`) | Проверка REST API (`httpx`) и реального SQL-запроса `SELECT 1;` к PostgreSQL (`psycopg`) |
| **CLI-помощник** (`assistant/cli.py`) | Генерация тестов по `specs/` и разбор падений через профили `cloud_openai` / `local_ollama` |
| **Безопасность и конфиг** | Хранение ключей только в `.env`, понятная ошибка при отсутствии `LLM_API_KEY` без traceback |
| **Качество кода** | Единый стиль и линтинг через `ruff` |

### Быстрый старт

1. Подготовьте окружение и локальную БД PostgreSQL:

```sh
cp .env.example .env
docker compose up -d
docker ps --filter name=qa-postgres
```

2. Запустите автотесты и линтер:

```sh
.venv/bin/pytest -v
.venv/bin/ruff check .
```

3. Запустите QA-помощника из терминала:

```sh
.venv/bin/python -m assistant.cli specs/example.md --prompt generate_test --profile cloud_openai
```
