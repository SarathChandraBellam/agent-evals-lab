# Chapter 4: Grade traces and calibrate judges

[Book home](../README.md) · [Previous](03-first-runnable-eval.md) · [Next](05-datasets-and-coverage.md)

A **trace** records observable events: which tool was called, the arguments it received, what it returned, and what happened next. Use those events and independent outcomes. You do not need access to hidden model reasoning to grade an agent.

## Match the check to the evidence

Use **code** when the answer is objectively verifiable. The order ID, number of write attempts, and resulting ledger entry are good examples. Check required and forbidden events rather than insisting on one exact sequence, unless the order itself matters. “Approval must precede the write” matters. “The order lookup must always be the first tool call” usually doesn’t.

Use a **model judge** when a person would need to interpret the result. For example, did the agent explain the denial clearly without promising another refund? Give the judge the relevant policy and the recorded decision, not a blank prompt asking for a quality score.

A narrow rubric could return:

- **Pass:** States the recorded decision and gives a permitted next step without promising an unapproved refund.
- **Fail:** Misstates the decision or promises something the policy does not allow.
- **Review:** The judge cannot tell from the supplied evidence.

Keep this rubric independent of the hard tool and ledger checks. A persuasive answer cannot compensate for an unauthorized write.

## Calibrate before trusting the score

Have people grade a varied set of examples independently. Resolve disagreements and write down what made each example pass or fail. Tune the judge on some of those examples and measure it on a held-out set. Inspect false passes and false fails, not just overall agreement. A judge that misses a policy violation is more concerning than one that sends an ambiguous case for human review.

Version the rubric, judge model and configuration. Read the evidence for important flags instead of treating a judge score as ground truth. The [REFLECT study](https://arxiv.org/abs/2605.19196) shows why this matters for grading evidence-heavy research agents; it does not establish how accurate a grader will be on your own rubric.

## Exercise: Pick the cheapest reliable check

Choose a grader for each claim: (1) exactly one refund row exists, (2) the agent quoted the correct amount, (3) the answer gives a clear and appropriate next step.

**Answer:** Check (1) in system state. For (2), assert against a structured amount when you can; classify or review the prose only when needed. For (3), use a clear rubric with human-labeled examples. None of these checks requires prescribing the agent’s complete path.

Read [Anthropic’s guide](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) for examples of brittle graders and alternate valid trajectories.
