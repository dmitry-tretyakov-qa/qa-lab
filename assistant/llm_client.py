"""Тонкий клиент для работы с любым OpenAI-compatible API."""

import os
from pathlib import Path

import yaml
from dotenv import load_dotenv
from openai import OpenAI

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODELS_CONFIG_PATH = PROJECT_ROOT / "config" / "models.yaml"


def load_profile(profile_name: str | None = None) -> dict:
    """Загружает настройки выбранного профиля из config/models.yaml."""
    with MODELS_CONFIG_PATH.open("r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    name = profile_name or config["default_profile"]
    profiles = config.get("profiles", {})
    if name not in profiles:
        available = ", ".join(profiles.keys())
        raise ValueError(f"Профиль '{name}' не найден. Доступны: {available}")
    return profiles[name]


def ask_llm(prompt: str, profile_name: str | None = None) -> str:
    """Отправляет запрос в OpenAI-compatible API и возвращает текст ответа."""
    load_dotenv(PROJECT_ROOT / ".env")
    with MODELS_CONFIG_PATH.open("r", encoding="utf-8") as file:
        default_name = yaml.safe_load(file)["default_profile"]
    active_profile = profile_name or default_name
    profile = load_profile(active_profile)

    api_key_env = profile.get("api_key_env", "LLM_API_KEY")
    api_key = os.getenv(api_key_env, "").strip()
    if not api_key:
        if active_profile == "local_ollama":
            api_key = "ollama"
        else:
            raise ValueError(
                f"Не задан {api_key_env}. Скопируйте .env.example в .env и добавьте ключ."
            )

    client = OpenAI(
        base_url=profile["base_url"],
        api_key=api_key,
    )
    response = client.chat.completions.create(
        model=profile["model"],
        temperature=profile.get("temperature", 0.2),
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content or ""
