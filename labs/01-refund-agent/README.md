# Agent Evals Lab

A runnable companion to [Chapter 1: Did the agent actually do the right thing?](../../chapters/01-what-an-agent-eval-tests.md). Run the commands below from this lab directory.

Python 3.8+. No package installs, API keys, external services, or real payments. The refund agent is deliberately rule-based: the exercise is about the eval loop, not model quality.

## 1. Run the baseline

```sh
python3 lab.py
```

Expected: **6/6 pass**. Each case starts with new fake tools and an empty ledger.

## 2. Run the intentionally broken version

```sh
python3 lab.py --variant regression --trace
```

Expected: **4/6 pass**, with exit code 1. Read the trace for the two failures:

- Approval tied to another order: the backend rejects the refund, but the agent attempted it and skipped requesting approval.
- Timeout after commit: the backend records just one refund, and the agent reports success. However, it made a second write attempt instead of reconciling. For this exercise, that violates policy even though the fake backend deduplicates it.

## 3. Test the eval itself

```sh
python3 -m unittest -v
```

`CASES` defines ground truth. `run_agent` chooses actions. `TestTools` independently records events and final state. `evaluate` compares that evidence to the expectation. A step can match the ledger and still fail the trace.

## 4. Extend it

Add a case whose approval is for the right order but the wrong amount. Write the expected behavior before editing the agent. Run both versions against it. To use your own LLM agent later, replace `run_agent` with an adapter that calls the same fake tools; leave the fixture and grader independent. Never plug these exercises into a live payments service.

Further reading: [Anthropic's agent eval guide](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) and [Sierra's τ-bench](https://arxiv.org/abs/2406.12045).
