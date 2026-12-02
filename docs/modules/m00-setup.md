# M0 Setup and a live skeleton

Week 1 · 10 hours · starts from an empty repo

One command sets up your machine, and by the end of the week a bare agent answers questions at a public URL with every model call traced.

## Goals

By the end you can:

- Set up the repo on a clean machine with `make setup` and explain what each step installed.
- Run one τ-bench airline task from the command line and read its result file.
- Deploy a FastAPI chat service to Fly.io and find any request's trace in Langfuse.
- Ship changes through Claude Code with tests first, one change per pull request, and CI that blocks a failing build or a committed secret.

## What changes in the agent

Version 0 is a single model call with the airline policy as the system prompt. It has no tools. It runs on Fly.io behind a shared password, and every call lands in Langfuse as a trace.

## Steps

1. **Accounts checklist (15 minutes).** GitHub, Anthropic Console (API key and a monthly spend limit), Fly.io, and Langfuse Cloud. OpenAI is optional.
2. **`make setup`.** Installs uv and Python 3.12, installs Ollama and pulls one local model sized for 16 GB, checks for Docker, installs τ-bench, writes `.env` from your keys, and runs the smoke tests. It prints each step as it runs.
3. **`AGENTS.md`.** Project rules for any coding agent: run the tests before each commit, one change per pull request, keys stay in `.env`.
4. **One benchmark task.** Run one airline task with τ-bench's stock agent, read the trajectory, and extrapolate the cost of a full 30-task train run into `notes/costs.md`.
5. **Judge check.** Confirm whether τ-bench's LLM judge runs on a Claude model through LiteLLM, and record the answer.
6. **Version 0.** A FastAPI `/chat` endpoint with streaming, a one-page chat UI, and Langfuse tracing on every model call.
7. **Deploy.** `fly launch`, keys through `fly secrets`, and a GitHub Actions workflow that runs the tests and deploys on merge to `main`.
8. **Guards.** Pre-commit hooks for ruff, gitleaks (secret scanning), and pytest.

## Done when

`make check m=0` passes:

- `make setup` exits cleanly on a fresh clone.
- CI is green on `main` and the deploy workflow has run.
- The live URL returns a chat reply, and the check finds that request's trace through the Langfuse API.
- The secret scanner rejects a commit with a planted fake key.
- `notes/costs.md` holds the measured cost of one task and the estimate for a train run.

**Test out:** if you have shipped a traced service through CI to a cloud host, run `make setup`, deploy version 0, and go to M1.

## Sources

**Core:** [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) · Anthropic docs · current · 35 minutes. Project instructions, giving Claude a check to run, hooks, permissions, and parallel sessions.

**Optional:**

- [Agentic engineering patterns](https://simonwillison.net/guides/agentic-engineering-patterns/) · Simon Willison · 2026 · 45 minutes for the principles, working-with-agents, and testing chapters. The red/green TDD and "first run the tests" chapters are this module's habits.
- [Get started with LLM tracing](https://langfuse.com/docs/observability/get-started) · Langfuse · current · 15 minutes. Pair it with the [LiteLLM integration](https://langfuse.com/integrations/frameworks/litellm-sdk).
- [Software is changing (again)](https://www.youtube.com/watch?v=LCEmiRjPEtQ) · Andrej Karpathy · June 2025 · 40 minutes. Framing for why this work matters, no workflow content.

**Reference:** [Fly.io FastAPI guide](https://docs.fly.io/python/frameworks/fastapi) with [uv in Docker](https://docs.astral.sh/uv/guides/integration/docker/), [uv in GitHub Actions](https://docs.astral.sh/uv/guides/integration/github/), and [Claude Code memory](https://code.claude.com/docs/en/memory) (Claude Code reads `AGENTS.md` when no `CLAUDE.md` exists).

**Version notes:** the Langfuse Python SDK is on v5 and Langfuse Cloud accepts traces over OpenTelemetry only since November 16, 2026, so tracing code from v2 or v3 tutorials fails.

## Outro

You now have the pipeline every later module ships through: commit, CI, deploy, trace. The agent answers from the policy text alone, and when a customer asks about a reservation it invents the details because it has no way to look them up. Ask it five questions about real reservations in the τ-bench database and record the wrong answers in `notes/m00-failures.md`. M2 fixes them with read-only tools, and M3 turns them into eval cases.
