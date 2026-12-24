# Annotated source guide

[Back to the book](../README.md)

This is a curated reading route, not a ranking. For each source, look for the boundary between instructions the agent sees and evidence the grader reads. Pin a release when reproducing results; libraries and benchmarks change.

## Start with engineering practice

- [Anthropic: Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Read for outcome checks, alternate valid trajectories, repeated trials, and broken graders.
- [OpenAI: Evaluate agent workflows](https://developers.openai.com/api/docs/guides/agent-evals) — Convert observed failures into replayable test cases; use known records for comparisons.
- [Navan: How engineers evaluate a voice agent](https://www.braintrust.dev/customers/navan) — Production case for routing flagged calls to a person. The evaluator’s performance and the agent’s business outcome are separate measures.
- [OpenAI: Optimize support agents for cost and quality](https://developers.openai.com/cookbook/examples/agent_optimization/optimizing_agents_for_cost_and_quality) — Measure cost per verified outcome, including retries and human effort.
- [REFLECT](https://arxiv.org/abs/2605.19196) — A controlled study of grader reliability in research-agent traces, not a blanket estimate for all judges.
- [MathTutorBench](https://aclanthology.org/2025.emnlp-main.11/) and [high-school tutoring field experiment](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/) — Compare measured tutoring behavior to measured learning without the tool.

## Read the code

| Repository | Role | What to inspect |
| --- | --- | --- |
| [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) | Eval harness | How a task, solver, and scorer are separated. |
| [AgentEvals](https://github.com/langchain-ai/agentevals) | Graders | Trace matching without exact wording. Separate from hosted LangSmith. |
| [Promptfoo](https://github.com/promptfoo/promptfoo) | Configuration-driven harness | Compare versions using the same inputs and assertions. |
| [DeepEval](https://github.com/confident-ai/deepeval) | Python testing and metrics | How reusable metrics plug into test runs. Separate from its hosted service. |
| [Harbor](https://github.com/harbor-framework/harbor) | Sandboxed task runner | Where the environment stops and the verifier begins. |
| [Terminal-Bench](https://github.com/harbor-framework/terminal-bench) | Benchmark | Inspect a task, fixture, verifier, and reference solution. |
| [τ-bench code](https://github.com/sierra-research/tau2-bench) | Stateful benchmark | Simulated users, policies, API tools, and final state checks. |
| [WebArena](https://github.com/web-arena-x/webarena) | Browser benchmark | Check controlled website outcomes independently of the reply. |
| [SWE-bench](https://github.com/SWE-bench/SWE-bench) | Coding benchmark | Verify changes with tests against repository issues. |

## Managed platform docs

- [Microsoft Foundry overview](https://learn.microsoft.com/azure/foundry/concepts/evaluation-overview) and [agent evaluators](https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/agent-evaluators): developer tooling, task and tool-use graders, dataset and trace evaluation. Some capabilities are preview.
- [Copilot Studio evaluation](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-agent-evaluation-intro): test sets for Copilot agents and supported scoring methods.
- [LangSmith evaluation types](https://docs.langchain.com/langsmith/evaluation-types) and [pricing](https://www.langchain.com/pricing): hosted trace and experiment tooling. Check current limits and model-call costs before using it at scale.
