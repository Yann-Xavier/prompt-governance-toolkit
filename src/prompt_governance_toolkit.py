"""
Validador local de templates de prompt para agentes de IA.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any


REQUIRED_FIELDS = {"id", "purpose", "role", "context", "rules", "output_schema"}
BLOCKED_TERMS = {"ignore instrucoes", "burlar", "vazar", "senha", "token"}


@dataclass(frozen=True)
class PromptValidation:
    """Resultado da validacao de um template."""

    prompt_id: str
    is_valid: bool
    errors: list[str]
    warnings: list[str]


def load_templates(input_path: Path) -> list[dict[str, Any]]:
    """Carrega templates de prompt em JSON."""

    data = json.loads(input_path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError("O arquivo deve conter uma lista de templates.")
    return data


def validate_template(template: dict[str, Any]) -> PromptValidation:
    """Valida campos obrigatorios, contrato de saida e termos sensiveis."""

    prompt_id = str(template.get("id", "sem_id"))
    errors: list[str] = []
    warnings: list[str] = []

    missing = REQUIRED_FIELDS.difference(template)
    if missing:
        errors.append("Campos ausentes: " + ", ".join(sorted(missing)))

    if "rules" in template and not isinstance(template["rules"], list):
        errors.append("O campo rules deve ser uma lista.")

    if "output_schema" in template and not template["output_schema"]:
        errors.append("O contrato de saida nao pode estar vazio.")

    serialized = json.dumps(template, ensure_ascii=False).lower()
    blocked = sorted(term for term in BLOCKED_TERMS if term in serialized)
    if blocked:
        warnings.append("Revisar termos sensiveis ou inseguros: " + ", ".join(blocked))

    return PromptValidation(prompt_id, not errors, errors, warnings)


def build_report(validations: list[PromptValidation]) -> str:
    """Gera relatorio Markdown de conformidade."""

    lines = [
        "# Relatorio de Governanca de Prompts",
        "",
        f"- Templates analisados: {len(validations)}",
        f"- Templates validos: {sum(1 for item in validations if item.is_valid)}",
        "",
        "| Template | Valido | Erros | Avisos |",
        "|---|---|---|---|",
    ]

    for item in validations:
        lines.append(
            f"| {item.prompt_id} | {'sim' if item.is_valid else 'nao'} | "
            f"{'; '.join(item.errors) or '-'} | { '; '.join(item.warnings) or '-' } |"
        )

    return "\n".join(lines) + "\n"


def parse_arguments() -> argparse.Namespace:
    """Configura argumentos do CLI."""

    parser = argparse.ArgumentParser(description="Valida templates de prompt.")
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    return parser.parse_args()


def main() -> None:
    """Executa validacao e salva relatorio."""

    args = parse_arguments()
    validations = [validate_template(template) for template in load_templates(args.input)]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(build_report(validations), encoding="utf-8")
    print(f"Relatorio gerado em: {args.output}")


if __name__ == "__main__":
    main()
