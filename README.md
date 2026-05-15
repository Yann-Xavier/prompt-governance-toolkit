# Prompt Governance Toolkit

Toolkit Python para validar templates de prompt, contratos de saida e guardrails antes de usar agentes de IA em processos operacionais.

## Objetivo

- Separar prompt em blocos auditaveis.
- Validar campos obrigatorios.
- Detectar instrucoes inseguras.
- Gerar relatorio de conformidade.

## Como executar

```bash
python src/prompt_governance_toolkit.py --input data/prompts.json --output reports/governance_report.md
```

## Como testar

```bash
python -m unittest discover -s tests
```
