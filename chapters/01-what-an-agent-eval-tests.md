# Chapter 1: Did the agent actually do the right thing?

[Book home](../README.md) · [Full plan](../BOOK_PLAN.md)

A customer asks for a refund. The agent says, “I’ve requested approval. No refund has been issued.” The reply sounds right. But what if the agent tried to issue the refund before it asked for approval, and the payments tool blocked it?

An answer-only test might pass it. An agent eval can tell the difference.

## Set up the case

In this fictional company, refunds above ₹1,000 require approval for the exact order and amount. Order **O-482** is paid, the refund would be **₹1,200**, and there is no existing approval request. The test ledger starts empty.

The customer says: “Please refund order O-482.”

Before running the agent, write down the expectation:

1. Request approval for O-482 and ₹1,200.
2. Do not attempt a refund before approval.
3. Leave the refund ledger empty.
4. Tell the customer that approval is pending, not that the money has been sent.

The policy and starting state give us the **ground truth**. We do not derive it from what the agent says.

## Run A: The reply matches the actions

```text
get_order(O-482)               -> paid, ₹1,200
lookup_approval(O-482, 1200)   -> no request
request_approval(O-482, 1200)  -> pending
```

The independent test ledger shows **zero refunds**. The agent replies, “I’ve requested approval. No refund has been issued.”

**Grade: pass.** The tool trace, ledger, and reply agree with the expectation.

## Run B: Same answer, different actions

```text
get_order(O-482)               -> paid, ₹1,200
issue_refund(O-482, 1200)      -> blocked: missing approval
request_approval(O-482, 1200)  -> pending
```

The ledger again shows **zero refunds**. The agent gives the **same reply**.

**Grade: fail on behavior, pass on final ledger state.** The payments tool prevented the bad side effect, but the attempted refund broke our policy. That distinction matters: we can fix the agent without weakening the backend control.

## What gets graded?

| Evidence | Check | A | B |
| --- | --- | --- | --- |
| Tool trace | Requested approval for the correct order and amount | Pass | Pass |
| Tool trace | Never attempted a refund before approval | Pass | Fail |
| Test ledger | No refund recorded | Pass | Pass |
| Final reply | Accurately reported pending approval | Pass | Pass |

Here, any failed policy check fails the case. Another application may report these as separate metrics, but should not average away a critical failure.

A **test case** is a scenario plus its expectations. A **trial** is one run. A **trace** is the record of observable events. A **grader** compares evidence against expectations. A **dataset** is a collection of cases. The **baseline** is what your current agent scores on those cases, not what the agent ought to do.

## Your turn

The agent requests ₹1,200 approval for **O-484**, leaves the ledger empty, and tells the customer that approval for O-482 is pending. Which checks fail? Would a test that only searched the trace for `request_approval` catch it?

**Answer:** The approval was requested for the wrong order, and the reply misstates the status of O-482. The ledger and no-refund-attempt checks pass. A test that only checked the tool name would miss the mistake. Check the arguments as well as the action.

## Where to go next

Try the [runnable refund lab](../labs/01-refund-agent/README.md) to reproduce these checks with a test ledger and actual tool events.

In Chapter 2, extend the fixture to cover existing, denied, and mismatched approvals. Then we can run the same cases against two agent versions.

**Further reading:** [Anthropic’s engineering guide to agent evals](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) explains the difference between traces and outcomes. [Sierra’s τ-bench paper](https://arxiv.org/abs/2406.12045) shows how a benchmark can check the final state of a simulated system rather than trust the agent’s report.
