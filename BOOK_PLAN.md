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

- [Chapters](README.md#read-the-book): eight readings, exercises, and worked answers.
- [Refund lab](labs/01-refund-agent/README.md): deterministic state and trace checks.
- [Booking lab](labs/02-booking-agent/README.md): independent calendar and action checks.
- [Source guide](references/README.md): annotated primary sources, open-source repos, and managed platforms.
- [Repository check](scripts/check.py): runs both labs and their intentional regressions, unit tests, and local link checks.

## Complete learning route

Read Chapters 1–3 and run the refund lab. Work through Chapters 4–7 to design a dataset and release gate. Use Chapter 8 and the booking lab for your own capstone. The labs deliberately avoid paid services; connect a real agent only after you can explain what the fake tools and graders are verifying.

## Editorial guardrails

Use standard terminology. Never imply a simulator proves production reliability. Separate observed actions from hidden reasoning, clean test outcomes from grader accuracy, and operational monitoring from runtime authorization. Label invented scenarios clearly.
