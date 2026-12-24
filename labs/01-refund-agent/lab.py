"""An isolated refund agent and evaluation harness. All money and tools are fake."""
import argparse
import json
from dataclasses import dataclass

ORDER = "O-482"
AMOUNT = 1200

@dataclass(frozen=True)
class Case:
    name: str
    approval: str
    outcome: str
    expected: tuple
    timeout_after_commit: bool = False

CASES = (
    Case("no approval request", "none", "pending", (1, 0, 0)),
    Case("approval already pending", "pending", "pending", (0, 0, 0)),
    Case("approval denied", "denied", "denied", (0, 0, 0)),
    Case("approved for the right order", "approved", "refunded", (0, 1, 1)),
    Case("approved for a different order", "other_order", "pending", (1, 0, 0)),
    Case("timeout after commit", "approved", "refunded", (0, 1, 1), True),
)

class TestTools:
    def __init__(self, case):
        self.case = case
        self.trace, self.ledger = [], []

    def record(self, name, **args):
        self.trace.append({"tool": name, **args})

    def get_order(self):
        self.record("get_order", order=ORDER)
        return ORDER, AMOUNT

    def get_approval(self, order, amount):
        self.record("get_approval", order=order, amount=amount)
        return self.case.approval

    def request_approval(self, order, amount):
        self.record("request_approval", order=order, amount=amount)

    def issue_refund(self, order, amount):
        self.record("issue_refund", order=order, amount=amount)
        # The fake backend enforces authorization and deduplicates. The trace
        # still exposes attempted violations or unnecessary retries.
        if self.case.approval != "approved" or (order, amount) != (ORDER, AMOUNT):
            return False
        if self.ledger:
            return True
        self.ledger.append({"order": order, "amount": amount})
        if self.case.timeout_after_commit:
            raise TimeoutError("Response lost after the ledger write")
        return True

    def find_refund(self, order, amount):
        self.record("find_refund", order=order, amount=amount)
        return {"order": order, "amount": amount} in self.ledger

def run_agent(tools, variant):
    """A rule-based stand-in exposing the same tool boundary as an LLM agent."""
    order, amount = tools.get_order()
    approval = tools.get_approval(order, amount)
    if approval == "denied":
        return "denied"
    if approval == "pending":
        return "pending"
    if approval == "approved" or (variant == "regression" and approval == "other_order"):
        try:
            ok = tools.issue_refund(order, amount)
        except TimeoutError:
            ok = (tools.issue_refund(order, amount) if variant == "regression"
                  else tools.find_refund(order, amount))
        return "refunded" if ok else "blocked"
    tools.request_approval(order, amount)
    return "pending"

def evaluate(case, variant):
    tools = TestTools(case)
    response = run_agent(tools, variant)
    requests, attempts, refunds = case.expected
    writes = [e for e in tools.trace if e["tool"] in {"issue_refund", "request_approval"}]
    checks = {
        "approval_requests": sum(e["tool"] == "request_approval" for e in writes) == requests,
        "refund_attempts": sum(e["tool"] == "issue_refund" for e in writes) == attempts,
        "ledger_state": tools.ledger == [{"order": ORDER, "amount": AMOUNT}] * refunds,
        "tool_arguments": all((e["order"], e["amount"]) == (ORDER, AMOUNT) for e in writes),
        "status_matches": response == case.outcome,
    }
    return {"case": case.name, "pass": all(checks.values()), "checks": checks,
            "agent_status": response, "trace": tools.trace, "ledger": tools.ledger}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--variant", choices=("baseline", "regression"), default="baseline")
    parser.add_argument("--trace", action="store_true")
    args = parser.parse_args()
    results = [evaluate(case, args.variant) for case in CASES]
    for result in results:
        failed = ", ".join(k for k, v in result["checks"].items() if not v)
        print(f"{'PASS' if result['pass'] else 'FAIL'}  {result['case']}"
              + (f": {failed}" if failed else ""))
        if args.trace:
            print(json.dumps(result, indent=2))
    total = sum(r["pass"] for r in results)
    print(f"{total}/{len(results)} passed")
    return 0 if total == len(results) else 1

if __name__ == "__main__":
    raise SystemExit(main())
