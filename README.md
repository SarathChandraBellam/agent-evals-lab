# Agent Evals Lab

A hands-on book about evaluating agents that use tools and take actions. Start with a trace and a test ledger. Work toward a release decision you can defend.

**Start reading:** [Chapter 1: Did the agent actually do the right thing?](chapters/01-what-an-agent-eval-tests.md)

**See the route:** [Book plan](BOOK_PLAN.md)

One fictional refund agent runs through the book. The opening exercise is on paper: no installs, model account, or real payments. The [runnable refund lab](labs/01-refund-agent/README.md) lets you compare a baseline with an intentionally broken agent.

## Try the lab

From the repository root, run `python3 labs/01-refund-agent/lab.py`. The baseline should pass all six cases. Add `--variant regression --trace` to see why two cases fail. No API keys or packages required.

## Reading order

1. [What an agent eval tests](chapters/01-what-an-agent-eval-tests.md)
2. Turn policy into test cases and fixtures
3. Run the agent and write a deterministic grader
4. Grade traces and calibrate model judges
5. Build datasets from real failures
6. Compare versions and decide what to ship
7. Evaluate production behavior and close the feedback loop
8. Explore open-source tools, managed platforms, and the capstone

Only Chapter 1 is published here so far. The [book plan](BOOK_PLAN.md) shows what the later chapters will teach and what readers will build.
