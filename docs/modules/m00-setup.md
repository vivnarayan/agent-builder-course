# M0 Setup and a live skeleton

Week 1 · 10 hours · starts from an empty repo

One command sets up your Mac, and by the end of the week a bare agent answers questions behind a password on your machine, with every model call traced. Nothing in this module costs money beyond your Claude Max plan.

## Goals

By the end you can:

- Set up the repo on a clean Mac with `make setup` and explain what each step installed.
- Run one τ-bench airline task from the command line, read its result, and turn its cost into a budget for a 30-task run.
- Serve a FastAPI chat endpoint locally and find any request's trace in Langfuse.
- Ship changes through Claude Code with tests first, one change per pull request, and CI that blocks a failing build or a committed secret.

## What changes in the agent

Version 0 is a single model call with the airline policy as the system prompt. It has no tools. It runs on your Mac behind a shared password, and every call lands in Langfuse as a trace.

## How the pieces fit

| Piece | What runs it | Cost |
|---|---|---|
| Your agent's model calls | Anthropic API through the `anthropic` Python SDK | Paid from the $100 a month of API credits that come with Claude Max |
| The simulated customer and the τ-bench judge | Claude Haiku 5.5 through LiteLLM | Paid from the same credits |
| The chat service | uvicorn on your Mac, port 8000 | $0 |
| Public URL, optional | Tailscale Funnel | $0 on the Personal plan |
| Tracing | Langfuse Cloud, Hobby plan | $0, 50,000 units a month, 30 days of history |
| CI | GitHub Actions | $0 within the free minutes |

The public leaderboard uses `gpt-5.5` as the customer. With Haiku in that seat, your scores compare with each other across modules and not with leaderboard numbers. M3 measures how often the simulator itself causes a failure. A local 9B model on Ollama was tried for this seat and dropped: with Ollama's default 4,096-token context and thinking on, it had not finished one airline conversation after 14 minutes.

## Steps

### 1. Accounts (20 minutes)

| Account | What you do | What goes in `.env` |
|---|---|---|
| GitHub | Sign in with `gh auth login` | Nothing |
| Claude Console API credits | In claude.ai, open Settings > Billing > API credits and link a Console organization. Then create an API key at platform.claude.com. New Max subscribers can claim after 7 days. | `ANTHROPIC_API_KEY` |
| Langfuse Cloud | Sign up for the Hobby plan, create a project, open Project settings > API keys | `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY` |
| Tailscale, optional | Install the Mac app and sign in. Skip it if you only use the agent on your own machine. | `PUBLIC_URL`, later |

The API credits expire at the end of each billing cycle and do not roll over. When they run out, API requests fail until the next month's credits arrive, and nothing is charged to your plan. Leave auto-reload off and buy no credits, and the $100 is a hard monthly cap.

### 2. Create the agent repo and run `make setup`

Your agent lives in its own private repo. The course repo holds the instructions and the checks, and your repo holds your code.

```bash
gh repo create airline-agent --private --clone
cd airline-agent
git clone --depth 1 https://github.com/vivnarayan/agent-builder-course /tmp/course
cp -R /tmp/course/starter/. .
git add -A && git commit -m "Start from the course starter"
make setup
```

The starter holds scaffolding only: a `Makefile`, `scripts/setup.sh`, `.env.example`, `.python-version`, `.gitignore`, and a `pyproject.toml` that pins the course checks to the `m00` tag. It holds no agent code.

`make setup` prints each step as it runs and skips work already done:

1. Checks for Homebrew and installs uv.
2. Installs Python 3.12. τ-bench v2.0.0 imports `audioop`, which Python 3.13 removed, so `.python-version` pins 3.12.
3. Clones τ-bench at the `v2.0.0` tag into `vendor/tau2-bench`. The package named `tau2` on PyPI is an unrelated chemistry library, so the repo installs τ-bench from this clone. The airline tasks, database, and policy sit in that clone too.
4. Runs `uv sync` for τ-bench, the course checks, pytest, ruff, and pre-commit.
5. Creates `.env` from `.env.example` on the first run. Fill in the keys from step 1, set `CHAT_PASSWORD` to a long random string (`openssl rand -hex 24`), and run `make setup` again.
6. Installs gitleaks and, once step 8 below adds the config, the git hooks.
7. Loads the airline train split as a smoke test.

Setup is done when it prints `Setup complete.` It exits with an error while any required key in `.env` is empty.

### 3. Write `AGENTS.md`

`AGENTS.md` holds the project rules every coding agent reads. Claude Code reads it when the repo has no `CLAUDE.md`. Start with these rules and add to them as the course goes:

- Run `uv run pytest` before every commit, and do not commit with a failing test.
- Write the failing test first, then the code that passes it.
- One change per pull request.
- Keys live in `.env` only. Never print, log, or commit them.
- Read `vendor/tau2-bench` for τ-bench behavior. Never edit it.

### 4. Run one benchmark task

Task 11 is a train task with one expected action and one fact the agent must tell the customer, so it runs both the database check and the communication judge.

```bash
make bench name=m00-task-11 ids=11
uv run tau2 view --file vendor/tau2-bench/data/simulations/m00-task-11
```

This runs τ-bench's stock agent on Claude Sonnet 5.5 through LiteLLM, with Claude Haiku 5.5 playing the customer and judging what the agent said. `make bench` passes empty model arguments to all three, since τ-bench sends `temperature: 0` by default and Claude Sonnet 5.5 rejects any temperature setting with a 400 error. Read the trajectory: every customer turn, tool call, and agent reply, then the reward and which check passed or failed. With no OpenAI key in `.env`, a finished run with a reward also confirms that nothing in the airline scoring calls an OpenAI model. All 50 airline tasks are scored on the database state and on the facts communicated, and the natural-language assertion judge, the one that defaults to an OpenAI model, never runs on them.

The result file records `agent_cost` and `user_cost` for the run, from LiteLLM's price table. Add them for the cost of one task. Write the numbers into `notes/costs.md` with these two lines, which the check reads:

```
task_cost_usd: 0.41
train_run_usd: 12.30
```

`train_run_usd` is the cost of all 30 train tasks, estimated from the one task. The example numbers are placeholders. Compare yours against the $100 monthly credit: it decides how many full runs you can afford each month, and M1 uses it to pick a default model.

### 5. Version 0

Build it with Claude Code, tests first, in small pull requests. The check calls it through this contract, so keep to it:

- `app/main.py` exposes a FastAPI app named `app`. `make serve` runs it on port 8000.
- `POST /chat` takes JSON `{"message": "...", "session_id": "..."}` and streams the reply as text.
- HTTP basic auth guards `/chat`. Any username works, and the password is `CHAT_PASSWORD`. A missing or wrong password returns 401.
- The system prompt is the airline policy, read from `vendor/tau2-bench/data/tau2/domains/airline/policy.md`.
- `GET /` serves a one-page chat UI. It can be a single HTML file.

For tracing, add `anthropic`, `fastapi`, `uvicorn`, `langfuse`, and `opentelemetry-instrumentation-anthropic` with `uv add`. Langfuse traces Anthropic calls through OpenTelemetry. Call these once at startup, before the first model call:

```python
from langfuse import get_client
from opentelemetry.instrumentation.anthropic import AnthropicInstrumentor

langfuse = get_client()
AnthropicInstrumentor().instrument()
```

Wrap each request's model call in `langfuse.propagate_attributes(session_id=...)` so the trace carries the request's session ID. The check sends a request with a fresh session ID and looks for that session in Langfuse. A long-running server needs no explicit flush, since the client sends in the background and flushes on exit. A short script calls `langfuse.flush()` before it exits.

### 6. A public URL, optional

To reach the agent from your phone or share it, Tailscale Funnel gives the Mac a fixed HTTPS address:

```bash
tailscale funnel 8000
```

The address looks like `https://your-mac.your-tailnet.ts.net` and stays the same across restarts. Put it in `.env` as `PUBLIC_URL` and the check tests it too. The password guards it, since anyone with the link can reach the endpoint. Cloudflare's free quick tunnels do not carry server-sent events and change address on every start, so they are a poor fit here.

### 7. CI

Add `.github/workflows/ci.yml`. It runs on every pull request and every push to `main`:

```yaml
name: CI
on:
  pull_request:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
        with:
          fetch-depth: 0
      - uses: gitleaks/gitleaks-action@v3
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
      - uses: astral-sh/setup-uv@v10.4.1
      - run: make vendor
      - run: uv sync
      - run: uv run ruff check
      - run: uv run pytest
```

Unit tests in CI must not call the Anthropic API. Mock the client, and keep the live calls for `make check`. gitleaks-action needs no license key on a personal account.

### 8. Guards

Add `.pre-commit-config.yaml`, then run `uv run pre-commit install`:

```yaml
repos:
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.17.6
    hooks:
      - id: ruff-check
      - id: ruff-format
  - repo: local
    hooks:
      - id: gitleaks
        name: gitleaks
        entry: gitleaks git --pre-commit --redact --staged --verbose
        language: system
        pass_filenames: false
      - id: pytest
        name: pytest
        entry: uv run pytest -q
        language: system
        pass_filenames: false
```

The gitleaks hook is defined locally and runs the gitleaks 8.30.1 that `make setup` installed. Keep its id `gitleaks`, since the check runs the hook by that id. Both upstream hooks fail on this setup: `gitleaks` builds with Go on first use and the Go download fails with a certificate error under uv's Python, and `gitleaks-system` passes file names to a command that accepts none.

## Done when

Start the service with `make serve` in one terminal, then run `make check m=0` in another. It passes when:

- `.env` has every required key, τ-bench sits at `v2.0.0`, and the airline train split loads 30 tasks.
- `AGENTS.md` exists with your rules.
- The latest CI run on `main` is green and a workflow runs gitleaks.
- The pre-commit hook is installed and rejects a planted fake key. The check plants it in a throwaway repo that uses your config, so your own index is never touched.
- `/chat` returns 401 without the password and with a wrong one.
- `/chat` answers a question with the password, and the check finds that request's session in Langfuse within 90 seconds.
- If `PUBLIC_URL` is set, it answers too.
- `notes/costs.md` holds `task_cost_usd` and `train_run_usd`.
- `notes/m00-failures.md` lists 5 wrong answers, from the outro below.

Then tag the module: `git tag m00-done && git push --tags`.

**Test out:** if you have shipped a traced service through CI before, run `make setup`, build version 0 against the contract in step 5, pass `make check m=0`, and go to M1.

## Sources

**Core:** [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) · Anthropic docs · current · 35 minutes. Project instructions, giving Claude a check to run, hooks, permissions, and parallel sessions.

**Optional:**

- [Agentic engineering patterns](https://simonwillison.net/guides/agentic-engineering-patterns/) · Simon Willison · 2026 · 45 minutes for the principles, working-with-agents, and testing chapters. The red/green TDD and "first run the tests" chapters are this module's habits.
- [Anthropic integration](https://langfuse.com/integrations/model-providers/anthropic) · Langfuse · current · 10 minutes. The instrumentor setup in step 5, with `propagate_attributes` for sessions and tags.
- [Software is changing (again)](https://www.youtube.com/watch?v=LCEmiRjPEtQ) · Andrej Karpathy · June 2025 · 40 minutes. Framing for why this work matters, no workflow content.

**Reference:** [API credits for subscribers](https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers), [τ-bench agent developer guide](https://github.com/sierra-research/tau2-bench/blob/v2.0.0/src/tau2/agent/README.md), [Tailscale Funnel](https://tailscale.com/kb/1223/funnel), [uv in GitHub Actions](https://docs.astral.sh/uv/guides/integration/github/), [Langfuse query via SDK](https://langfuse.com/docs/api-and-data-platform/features/query-via-sdk), and [Claude Code memory](https://code.claude.com/docs/en/memory) (Claude Code reads `AGENTS.md` when no `CLAUDE.md` exists).

**Version notes:**

- The Langfuse Python SDK is on v5.3. Since November 16, 2026, Langfuse Cloud rejects the v2 SDK's trace ingestion, so tracing code from v2 tutorials fails. v3 still traces. v5 removed `api.trace.get` and `api.trace.list`, and you query with `api.observations.get_many`.
- `LANGFUSE_HOST` still works and is deprecated. Use `LANGFUSE_BASE_URL`.
- τ-bench 2.0 scores are not comparable with 1.x leaderboard scores, and with Haiku as the customer they are not comparable with 2.0 leaderboard scores either.

## Outro

You now have the pipeline every later module ships through: commit, CI, a local service, a trace. The agent answers from the policy text alone, and when a customer asks about a reservation it invents the details because it has no way to look them up. Ask it five questions about real reservations in `vendor/tau2-bench/data/tau2/domains/airline/db.json` and record each question, the agent's answer, and the true answer as a list in `notes/m00-failures.md`. M2 fixes them with read-only tools, and M3 turns them into eval cases.
