# Agent Evals Lab

An eight-chapter, hands-on book for developers learning to evaluate agents that use tools and take actions. Start with two identical replies that hide different behavior. Finish by writing an eval and deciding whether a candidate is safe to ship.

## Read the book

1. [What an agent eval tests](chapters/01-what-an-agent-eval-tests.md)
2. [Turn policy into cases and fixtures](chapters/02-cases-and-fixtures.md)
3. [Run your first agent eval](chapters/03-first-runnable-eval.md)
4. [Grade traces and calibrate judges](chapters/04-traces-and-judges.md)
5. [Build a dataset that catches real mistakes](chapters/05-datasets-and-coverage.md)
6. [Compare versions and decide what ships](chapters/06-release-decisions.md)
7. [Turn production failures into next week’s tests](chapters/07-production-evals.md)
8. [Pick your tools and build the capstone](chapters/08-tools-and-capstone.md)

The [book plan](BOOK_PLAN.md) explains the learning route. The [annotated source guide](references/README.md) maps the open-source repositories, research, and managed platforms.

## Run the labs

Python 3.8+. No dependencies, API keys, real payments, or live calendars.

```sh
python3 labs/01-refund-agent/lab.py
python3 labs/02-booking-agent/booking.py
python3 scripts/check.py
```

Each lab also has a deliberately broken variant. Add `--variant regression --trace` to either lab command to see why the agent failed. That variant intentionally exits with status 1; the repo-wide check verifies those expected failures.

- [Refund lab](labs/01-refund-agent/README.md): six cases covering approvals, tool calls, and the refund ledger.
- [Booking lab](labs/02-booking-agent/README.md): five cases covering confirmation changes, unavailable slots, duplicates, and calendar reconciliation.

The agents are deliberately rule-based and the tools are fake. The examples teach how to design and verify evals; they are not claims about a production model or a voice stack.
