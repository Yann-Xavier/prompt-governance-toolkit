import unittest
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from prompt_governance_toolkit import validate_template  # noqa: E402


class PromptGovernanceToolkitTest(unittest.TestCase):
    def test_valid_template_passes(self):
        validation = validate_template(
            {
                "id": "agent",
                "purpose": "Classificar tickets.",
                "role": "Analista",
                "context": "Ticket recebido.",
                "rules": ["Nao inventar dados."],
                "output_schema": ["priority"],
            }
        )
        self.assertTrue(validation.is_valid)

    def test_missing_field_fails(self):
        validation = validate_template({"id": "agent"})
        self.assertFalse(validation.is_valid)


if __name__ == "__main__":
    unittest.main()
