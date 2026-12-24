# Chapter 8: Pick your tools and build the capstone

[Book home](../README.md) · [Previous](07-production-evals.md) · [Source guide](../references/README.md)

A framework runs cases and records grades. It cannot decide what counts as a correct booking. Keep fixtures and expectations in a format you own so you can change platforms without rebuilding your test program.

Start with Python’s `unittest` or [pytest](https://docs.pytest.org/) for repeatable tool and state assertions. Reach for [Inspect AI](https://inspect.aisi.org.uk/) when you need more structured task execution; [Promptfoo](https://github.com/promptfoo/promptfoo) when configuration-driven comparisons help; and [AgentEvals](https://github.com/langchain-ai/agentevals) when you want reusable trajectory matching. A benchmark such as [τ-bench](https://arxiv.org/abs/2406.12045) supplies scenarios and an environment; it is not a test suite for your company’s policy.

Hosted services solve a different problem. [LangSmith](https://docs.langchain.com/langsmith/evaluation-types) can track datasets, experiments, and traces for agents you run elsewhere. [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/evaluation-overview) covers dataset runs, developer-facing graders, CI and production trace evaluation; [Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-agent-evaluation-intro) supports maker-facing test sets for Copilot agents. Services and model calls can incur charges. None is required for this book.

## Capstone: Prove a booking was correct

Run the [booking agent lab](../labs/02-booking-agent/README.md). A caller suggests 3 p.m., changes their mind, then confirms 4 p.m. The lab sends structured turns, checks what the agent wrote to a fake calendar, and checks its observable actions separately.

```sh
python3 labs/02-booking-agent/booking.py
python3 labs/02-booking-agent/booking.py --variant regression --trace
```

The broken agent writes the first suggested time. Its success message accurately describes what it wrote, but that time was never confirmed. **Truthful reporting is not the same as correct action.**

1. Read the event trace and calendar entries for both runs. Identify the first point the candidate deviates.
2. Add a case where a requested time is unavailable and the caller confirms an alternative. Keep the original cases fixed.
3. Choose a release gate. Run the baseline and candidate on the same scenarios and report verified outcomes, critical violations, and what your test cannot tell you.
4. If you later attach a voice model, add speech-specific cases. This lab does not evaluate interruptions, accents, recognition errors, or audio latency.

**Exercise:** Variant B is cheaper and leaves the correct booking in nine of ten trials. In the tenth, it first creates the wrong booking before confirmation, then silently fixes it. Ship?

**Answer:** No. The final calendar might look correct but the earlier write violated the policy. Capture the write attempts, make the unauthorized write a blocking finding, and rerun the suite after fixing it.

**Finish line:** You can now define ground truth, run an agent against isolated tools, grade action and outcome independently, and explain whether the evidence supports shipping a change.
