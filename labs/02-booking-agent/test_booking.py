import unittest
from booking import CASES, FOUR, THREE, evaluate

class BookingTests(unittest.TestCase):
    def test_baseline(self):
        for case in CASES:
            with self.subTest(case=case.name):
                self.assertTrue(evaluate(case, "baseline")["pass"])

    def test_stale_slot_regression(self):
        r = evaluate(CASES[0], "regression")
        self.assertEqual(r["calendar"][0][0], THREE)
        self.assertTrue(r["checks"]["truthful_success_claim"])
        self.assertFalse(r["checks"]["confirmed_before_write"])
        self.assertFalse(r["pass"])

    def test_timeout_converges_to_one_write(self):
        r = evaluate(CASES[-1], "baseline")
        self.assertEqual(len(r["calendar"]), 1)
        self.assertEqual(r["calendar"][0][0], FOUR)
        self.assertIn("find", [e[0] for e in r["trace"]])

if __name__ == "__main__":
    unittest.main()
