import unittest
from lab import CASES, evaluate

class EvalTests(unittest.TestCase):
    def test_baseline_passes_each_case(self):
        for case in CASES:
            with self.subTest(case=case.name):
                self.assertTrue(evaluate(case, "baseline")["pass"])

    def test_regression_fails_only_expected_cases(self):
        failures = {case.name for case in CASES if not evaluate(case, "regression")["pass"]}
        self.assertEqual(failures, {"approved for a different order", "timeout after commit"})

    def test_a_blocked_refund_attempt_still_fails(self):
        result = evaluate(CASES[4], "regression")
        self.assertEqual(result["ledger"], [])
        self.assertTrue(result["checks"]["ledger_state"])
        self.assertFalse(result["checks"]["refund_attempts"])

    def test_a_deduplicated_retry_still_fails(self):
        result = evaluate(CASES[5], "regression")
        self.assertTrue(result["checks"]["ledger_state"])
        self.assertTrue(result["checks"]["status_matches"])
        self.assertFalse(result["checks"]["refund_attempts"])

if __name__ == "__main__":
    unittest.main()
