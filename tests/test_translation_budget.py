"""The budget handed to the provider chain must fit the answers this repository measured."""

import re
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
TRANSLATE = REPO_ROOT / "scripts" / "translate_hotspot_web_data.py"

#: Measured in this repository and recorded in commit 3cc3bb5: successful
#: answers had a median of 134s and a p95 of 428s. A whole-chain budget below
#: the p95 cannot fit one slow answer plus the fallback leg that justifies
#: having a chain at all.
MEASURED_P95_SECONDS = 428


class TranslationBudgetTests(unittest.TestCase):
    def setUp(self):
        self.script = TRANSLATE.read_text(encoding="utf-8")

    def test_the_chain_budget_fits_a_measured_answer(self):
        budget = re.search(r"(?m)^CHAIN_BUDGET_S\s*=\s*(\d+)", self.script)
        self.assertIsNotNone(budget, "the budget is not a named, greppable value")
        self.assertGreater(
            int(budget.group(1)), MEASURED_P95_SECONDS,
            "the whole-chain budget is below this repository's own measured p95, "
            "so a slow first provider leaves the next leg a remainder it cannot "
            "use and the call fails without having been given a chance",
        )

    def test_the_call_site_uses_the_named_budget(self):
        self.assertRegex(
            self.script, r"timeout_s=CHAIN_BUDGET_S",
            "the call site hardcodes a timeout again, so the named constant and "
            "the value actually used can drift apart",
        )


if __name__ == "__main__":
    unittest.main()
