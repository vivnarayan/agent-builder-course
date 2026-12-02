# Agent builder course

You build one airline customer-service agent over 18 weeks at 10 hours a week, and you finish with a deployed agent, a public repo, and pass rates measured on a public benchmark that other teams also report against.

The agent does the work of an airline's customer-service desk. It looks up reservations, changes and cancels flights, adds bags, and refuses what the airline policy forbids. It runs on the airline domain of [τ-bench](https://github.com/sierra-research/tau2-bench) (Sierra Research, MIT license), which ships a booking database, a written policy, 14 tools, 50 tasks with checkable outcomes, and a simulated customer that talks to your agent and tries to get what its task says it wants.

!!! note "Status: outline"
    Every module page has its goals, the changes it makes to the agent, the planned steps, the check that marks it done, its sources, and an outro. Step-by-step instructions, starter code, and the tests land module by module, starting with M0 to M3.

## How the course works

- **One agent, live from week 1.** M0 deploys a bare agent to Fly.io with tracing. Every later module changes that same agent and ships through the same pipeline.
- **Each module starts where the last one ended.** You tag the end of each module (`m03-done`), the next module starts from that tag, and every earlier test keeps running, so the test suite only grows.
- **Each module ends with a check.** `make check m=4` runs the module's tests. The module is done when the check passes.
- **Concepts come with the step that needs them.** Each module explains its ideas inline and lists one core source under an hour, plus optional sources for depth.
- **Test out when you already know it.** If you meet a module's goals on day one, run its check, do the steps that change the agent, and move on.
- **Develop on 30 tasks, test on 20.** τ-bench splits the 50 airline tasks into 30 train and 20 test tasks. You develop and gate merges on the train tasks and run the test tasks once, in M15, so the final numbers measure the agent and not your tuning.
- **Weekly rhythm:** 1 hour reading, 7 hours building, 1 hour on evals, and 1 hour writing a public build note.

## What it costs

| Item | Covered by | Notes |
|---|---|---|
| Coding agent | Your Claude Max plan | Claude Code does the pair programming. |
| The agent's model calls | Anthropic API, billed per token | Separate from Max. M0 measures the cost of one benchmark run, and you set a monthly cap in the Anthropic Console from that number. |
| Local development runs | Ollama on your Mac, no charge | A local open-weights model handles fast iteration. Hosted models run the checks. |
| Hosting | Fly.io | The agent and its MCP server run as two small Fly apps. Managed Postgres starts at $4 a month from M6. |
| Tracing | Langfuse Cloud | M0 sets it up. |
| Fine-tuning (M14) | MLX on your Mac, no charge | A 16 GB M3 fits LoRA training on small models. |

## Why this capstone

| Option | For | Against | Call |
|---|---|---|---|
| Airline customer service on τ-bench | Tested data, a simulated customer, checkable task outcomes, published model scores to compare against, and real regulation (DOT refund rules, the Air Carrier Access Act) for the governance module | The 50 tasks are fixed, so you write extra scenarios for long conversations and accessibility | Chosen |
| Clinic scheduling (the original plan) | Matches a health background | You hand-build the mock API and every test case, nobody else has checked them, and the domain sits close to health AI work | Dropped |
| Small-business support | Wide topic range | No shared benchmark, so every number is yours alone | Dropped |

## Before you start

- Python reading fluency and some hours with a coding agent.
- Accounts, listed in the M0 checklist: GitHub, Anthropic Console with an API key and a spend limit, Fly.io, and Langfuse Cloud. OpenAI is optional.

## Stack decisions

- **The agent calls the Anthropic SDK directly.** Adaptive thinking, effort levels, compaction, and cache controls are Anthropic-specific, and nobody has confirmed LiteLLM passes them through. LiteLLM stays where it earns its place: τ-bench uses it for the simulated customer, and M11 tests it for provider fallback.
- **τ-bench is pinned to v2.0.0** (released October 20, 2026). Its English scores do not compare with the 1.x leaderboard, so a leaderboard comparison in M15 pins v1.0.1 for that run.
- **MCP uses the official Python SDK v2** against the 2026-07-28 spec.

## Open questions

- τ-bench grades some tasks with an LLM judge whose default model is an OpenAI model. M0 checks whether the judge runs on a Claude model through LiteLLM. If it does not, the OpenAI key becomes required.
- M7 and M8 use Claude features that changed in 2026 (adaptive thinking, server-side compaction). Each module rechecks its features against the docs when its content gets written.
