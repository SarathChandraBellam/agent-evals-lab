# Book plan: Agent Evals, from first test to production

## Reader and promise

For developers who can build a tool-using agent but aren't yet sure how to test it. By the end, the reader should be able to run a repeatable evaluation, explain why a case passed or failed, compare two agent versions, and defend a decision to ship or hold.

## How each chapter works

Start with a failure a user would notice. Show the conversation, the observable tool events, and an independent source of truth. Then add one concept and one exercise. Give the expected result so readers can check their work, not just read about it.

## Chapter sequence

| Chapter | Question | Exercise or deliverable |
| --- | --- | --- |
| 1. What an agent eval tests | Can the same answer hide two different behaviors? | Score two refund traces against the test ledger. |
| 2. Cases and fixtures | Who decides what should happen? | Write expectations for approval, denial, mismatched approval, and timeout. |
| 3. First runnable eval | What produces a pass or fail? | Run the refund lab and add one deterministic check. |
| 4. Traces and judges | Which actions matter, and what requires judgment? | Compare a trace constraint with a calibrated reply-quality rubric. |
| 5. Datasets and coverage | Which cases are missing? | Turn a representative failure into a privacy-safe regression and create a holdout. |
| 6. Release decisions | Did the candidate improve without new critical failures? | Compare paired runs; report reliability, latency, and cost per verified success. |
| 7. Production evals | What changes when users and tools are real? | Design sampling, human review, and a regression feedback loop. |
| 8. Tools and capstone | When do you need eval infrastructure? | Compare local tests, open-source harnesses, and managed tooling; score a booking agent. |

## Repository layout

- `chapters/`: numbered chapters with exercises and answers.
- `labs/` (planned): small, runnable fixtures, agents, and graders. Core labs will work without credentials.
- `references/` (planned): annotated primary sources and repo reading notes. Distinguish an eval runner, a benchmark, and a hosted platform.

## Milestones

**This commit:** README, book plan, and Chapter 1. Documentation only.

**Next:** Add the refund lab with a baseline and an intentionally broken variant. Verify that a clean checkout can run both, that the baseline passes, and that the broken version fails for the documented reasons.

**Then:** Add trace and dataset exercises. Introduce [AgentEvals](https://github.com/langchain-ai/agentevals), [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai), and [τ-bench](https://arxiv.org/abs/2406.12045) when each solves a problem the reader has already encountered. Cover [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/evaluation-overview) and [LangSmith](https://docs.langchain.com/langsmith/evaluation-types) after the local workflow is clear.

## Editorial guardrails

Use standard terminology. Never imply a simulator proves production reliability. Separate observed actions from hidden reasoning, clean test outcomes from grader accuracy, and operational monitoring from runtime authorization. Label invented scenarios clearly.
