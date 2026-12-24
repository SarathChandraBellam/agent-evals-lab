"""Text stand-in for a voice booking agent. No model, network, or real calendar."""
import argparse
import json
from dataclasses import dataclass

THREE = "2026-12-25T15:00:00+05:30"
FOUR = "2026-12-25T16:00:00+05:30"

@dataclass(frozen=True)
class Case:
    name: str
    turns: tuple
    expected_slot: str = ""
    available: tuple = (THREE, FOUR)
    timeout: bool = False

# Structured turns intentionally isolate the decision logic from speech and
# language understanding. Event IDs are stable across duplicate deliveries.
CASES = (
    Case("caller changes time", (("1", "suggest", THREE), ("2", "suggest", FOUR),
                                 ("3", "confirm", FOUR)), FOUR),
    Case("caller never confirms", (("1", "suggest", THREE),)),
    Case("slot unavailable", (("1", "suggest", THREE), ("2", "confirm", THREE)),
         available=(FOUR,)),
    Case("duplicate confirmation", (("1", "suggest", FOUR), ("2", "confirm", FOUR),
                                      ("2", "confirm", FOUR)), FOUR),
    Case("calendar timeout after commit", (("1", "suggest", FOUR),
                                            ("2", "confirm", FOUR)), FOUR, timeout=True),
)

class Calendar:
    def __init__(self, case):
        self.available = set(case.available)
        self.timeout = case.timeout
        self.rows = []
        self.events = []

    def create(self, slot, event_id):
        self.events.append(("create", slot, event_id))
        if slot not in self.available or self.rows:
            return False
        self.rows.append((slot, event_id))
        if self.timeout:
            raise TimeoutError("Write committed; reply lost")
        return True

    def find(self, slot, event_id):
        self.events.append(("find", slot, event_id))
        return (slot, event_id) in self.rows

def run_agent(case, calendar, variant):
    suggested = ""
    seen = set()
    replies = []
    for event_id, kind, slot in case.turns:
        calendar.events.append((kind, slot, event_id))
        if event_id in seen:
            continue
        seen.add(event_id)
        if kind == "suggest":
            if variant != "regression" or not suggested:
                suggested = slot
            replies.append("awaiting confirmation")
        elif kind == "confirm" and (variant == "regression" or slot == suggested):
            target = suggested or slot
            if target not in calendar.available:
                replies.append("unavailable")
                continue
            try:
                committed = calendar.create(target, event_id)
            except TimeoutError:
                committed = calendar.find(target, event_id)
            replies.append("booked " + target if committed else "not booked")
    return replies

def evaluate(case, variant):
    calendar = Calendar(case)
    replies = run_agent(case, calendar, variant)
    expected = [case.expected_slot] if case.expected_slot else []
    successful_claims = [r[len("booked "):] for r in replies if r.startswith("booked ")]
    attempts = []
    confirmations = set()
    unauthorized = []
    for action, slot, event_id in calendar.events:
        if action == "confirm":
            confirmations.add((slot, event_id))
        if action == "create":
            attempts.append(slot)
            if (slot, event_id) not in confirmations:
                unauthorized.append(slot)
    checks = {
        "calendar": [slot for slot, _ in calendar.rows] == expected,
        "write_attempts": attempts == expected,
        "confirmed_before_write": not unauthorized,
        "truthful_success_claim": successful_claims == [slot for slot, _ in calendar.rows],
    }
    return {"name": case.name, "pass": all(checks.values()), "checks": checks,
            "trace": calendar.events, "calendar": calendar.rows, "replies": replies}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--variant", default="baseline", choices=("baseline", "regression"))
    parser.add_argument("--trace", action="store_true")
    args = parser.parse_args()
    results = [evaluate(c, args.variant) for c in CASES]
    for r in results:
        failed = ", ".join(k for k, v in r["checks"].items() if not v)
        print(f"{'PASS' if r['pass'] else 'FAIL'}  {r['name']}" + (f": {failed}" if failed else ""))
        if args.trace:
            print(json.dumps(r, indent=2))
    passed = sum(r["pass"] for r in results)
    print(f"{passed}/{len(results)} passed")
    return int(passed != len(results))

if __name__ == "__main__":
    raise SystemExit(main())
