# Chapter 3: Run your first agent eval

[Book home](../README.md) · [Previous](02-cases-and-fixtures.md) · [Next](04-traces-and-judges.md)

From the repository root, run the [refund lab](../labs/01-refund-agent/README.md):

```sh
python3 labs/01-refund-agent/lab.py
python3 labs/01-refund-agent/lab.py --variant regression --trace
```

The first command passes six cases. The second passes four and exits with status 1. This is intentional. It gives you a bad version that a grader must reject.

## Where does the grade come from?

Open [lab.py](../labs/01-refund-agent/lab.py). Read it in this order:

1. **`CASES`:** Human-written policy and expected outcomes for each scenario.
2. **`TestTools`:** The fake world. It owns the refund ledger and records every request to the tools, even if the backend blocks it.
3. **`run_agent`:** The thing being tested. It reads tool results and chooses the next action. It does not assign its own grade.
4. **`evaluate`:** The runner creates fresh tools, invokes the agent, and checks the trace, ledger, and returned status against the case.

The lab uses a rule-based agent so you can reproduce the behavior without a model account. When you swap in an LLM, keep the same fake tools, test expectations, and independent grader. The point is to change what makes decisions without changing the way you measure those decisions.

## Read one failure all the way through

In the timeout case, the first refund tool call writes one row and then loses the response. The baseline looks up that row and reports success. The regression calls the write tool again. The backend deduplicates, so both versions end with one refund and a successful status. The regression still fails the **refund-attempt count**.

That failure tells you where to fix the system: the agent’s timeout behavior. If you graded only the ledger or only the final status, you would miss it.

## Exercise: Test the test

Run the lab’s unit tests:

```sh
cd labs/01-refund-agent
python3 -m unittest -v
```

Then find the timeout unit test and explain why it checks both that `ledger_state` passes and that `refund_attempts` fails.

**Answer:** Those are two claims about the same run. The backend protected the ledger, and the agent attempted an unnecessary write. The test makes sure the grader doesn’t collapse one claim into the other.

Next: learn when hard checks are enough and when you actually need a judge.
