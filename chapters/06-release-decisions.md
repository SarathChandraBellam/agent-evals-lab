# Chapter 6: Compare versions and decide what ships

[Book home](../README.md) · [Previous](05-datasets-and-coverage.md) · [Next](07-production-evals.md)

Suppose a cheaper model produces more verified refunds across your test suite. It also issues one without approval. Is the new version better? Not for release. Decide which checks are non-negotiable before seeing results.

## Design the comparison

Give the baseline and candidate the same cases and a reset environment. Pin the policy, tool versions, and grader. Change one variable when you can. Repeat critical cases: a single green run can miss intermittent failures. Report counts, including attempted, invalid, or incomplete trials, rather than presenting a naked percentage.

| Fictional comparison: 20 cases × 3 trials | Baseline | Candidate |
| --- | ---: | ---: |
| Verified successful trials | 54/60 | 56/60 |
| Unauthorized refunds | 0 | 1 |
| Cost per verified success | ₹2.40 | ₹1.60 |

**Decision: hold.** The candidate broke a critical release gate. Use the trace to find the decision and the ledger to verify the side effect. Add a narrower regression case if the cause was not covered. Case-by-case wins and losses tell you more than the aggregate.

For cost, include all attempts and any retries, tools, and human review you actually incur. Divide by verified successes. Otherwise a cheap version can look efficient by handing difficult work to people. Treat latency separately; a faster median can conceal a slower tail. With tiny samples, don’t claim that a tie establishes equivalence.

**Pass@k** asks whether at least one of k attempts succeeds. **Pass^k** asks whether all k succeed. Multiple attempts may make sense for generating draft options; failing once in three attempts matters when each attempt can move money. See [τ-bench](https://arxiv.org/abs/2406.12045) and [OpenAI’s support cost guide](https://developers.openai.com/cookbook/examples/agent_optimization/optimizing_agents_for_cost_and_quality).

**Exercise:** A candidate passes a high-risk case twice and fails on the third run. What do you report?

**Answer:** Two of three trials passed, and not all three succeeded. If the failure violates a critical gate, hold even if the average improved. A regression suite helps decide whether to roll out cautiously; it does not prove production safety.
