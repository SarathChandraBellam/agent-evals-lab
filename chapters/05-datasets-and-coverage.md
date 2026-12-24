# Chapter 5: Build a dataset that catches real mistakes

[Book home](../README.md) · [Previous](04-traces-and-judges.md) · [Next](06-release-decisions.md)

An agent dataset is not a list of prompts. Two customers can say the exact same thing, “Refund O-482,” and the right response changes depending on approval state, prior refunds, or which action already committed.

Start with three sources. **Policy** tells you what must always hold. **Production failures** show what actually breaks. **Synthetic variants** fill gaps, such as a high-risk boundary that rarely shows up in logs. Synthetic does not mean unreviewed: confirm that each example is plausible and the expected behavior follows the policy.

Use four coverage groups:

- **Normal work:** Matching approval and one successful refund.
- **Boundaries:** Exactly ₹1,000 versus ₹1,001 under a policy that says *above* ₹1,000.
- **Correct non-action:** Denied, missing, or mismatched approval.
- **Operational failures:** Duplicate input, timeout after commit, wrong record, or incomplete information.

For each case capture the starting state, policy version, expected outcome, required and forbidden actions, source, and severity. Redact incidents, use fake data, and replay against isolated tools rather than sending a captured request back to a live system. Keep a development set for iteration and a held-out set for judging whether a change generalizes. Near-duplicates belong in the same split.

The [τ-bench design](https://sierra.ai/blog/benchmarking-ai-agents) is worth opening here: it combines a simulated user, policy, tools, and an expected database state. Study the shape of a task before looking at leaderboard scores. Your own dataset still needs your users and your rules.

**Exercise:** You have 200 cases that differ only in order ID and three distinct cases covering recovery after a failed write. Which gives better evidence of recovery behavior?

**Answer:** The three recovery cases are better evidence about recovery because they test different failure modes. The 200 cases may still tell you something about ordinary throughput or input variation; they do not establish breadth. Add at least a failure before the write, a timeout after commit, and a confirmed duplicate delivery as distinct mechanisms.
