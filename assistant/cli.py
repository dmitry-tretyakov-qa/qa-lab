"""CLI для запуска QA-помощника из терминала."""

import argparse
import sys
from datetime import datetime
from pathlib import Path

from assistant.llm_client import PROJECT_ROOT, ask_llm


def build_prompt(prompt_name: str, spec_path: Path) -> str:
    """Собирает итоговый запрос из шаблона в prompts/ и файла из specs/."""
    template_path = PROJECT_ROOT / "prompts" / f"{prompt_name}.md"
    if not template_path.is_file():
        raise FileNotFoundError(f"Шаблон промпта не найден: {template_path}")
    if not spec_path.is_file():
        raise FileNotFoundError(f"Файл спецификации не найден: {spec_path}")

    template = template_path.read_text(encoding="utf-8").strip()
    spec_content = spec_path.read_text(encoding="utf-8").strip()
    return f"{template}\n\n---\n\n{spec_content}"


def save_artifact(prompt_name: str, spec_path: Path, content: str) -> Path:
    """Сохраняет ответ LLM в папку artifacts/."""
    artifacts_dir = PROJECT_ROOT / "artifacts"
    artifacts_dir.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_path = artifacts_dir / f"{spec_path.stem}_{prompt_name}_{timestamp}.md"
    output_path.write_text(content, encoding="utf-8")
    return output_path


def main() -> None:
    """Точка входа CLI."""
    parser = argparse.ArgumentParser(description="Локальный QA-помощник")
    parser.add_argument("spec", help="Путь к файлу спецификации или лога (например, specs/api.md)")
    parser.add_argument(
        "--prompt",
        default="generate_test",
        help="Имя файла шаблона из prompts/ без .md (по умолчанию: generate_test)",
    )
    parser.add_argument(
        "--profile",
        default=None,
        help="Имя профиля из config/models.yaml (по умолчанию: default_profile)",
    )
    args = parser.parse_args()

    spec_path = Path(args.spec)
    if not spec_path.is_absolute():
        spec_path = PROJECT_ROOT / spec_path

    try:
        prompt = build_prompt(args.prompt, spec_path)
        answer = ask_llm(prompt, profile_name=args.profile)
        output_path = save_artifact(args.prompt, spec_path, answer)
    except (FileNotFoundError, ValueError) as exc:
        print(exc, file=sys.stderr)
        sys.exit(1)

    print(f"Ответ сохранён: {output_path}")


if __name__ == "__main__":
    main()
