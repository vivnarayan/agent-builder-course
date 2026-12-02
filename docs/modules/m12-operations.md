# M12 Shipping and operating agents

Weeks 14 to 15 · 20 hours · starts from `m11-done`

You turn the week-1 deployment into a service you can operate: durable state, real login, online evals on production traffic, canary releases, and one-command rollback.

## Goals

By the end you can:

- Keep conversation state and checkpoints in Postgres, so a task survives a machine restart mid-conversation.
- Log customers in through a hosted identity provider and bind each login to a τ-bench user ID.
- Run online evals on a 10% sample of production traces with your M3 judge, link customer feedback to traces, and watch it on a dashboard.
- Release through config-versioned prompts and models, a shadow run on replayed traffic, a canary, and one-command rollback, with runbooks for model upgrades and incidents.

## What changes in the agent

- Postgres state and checkpoints on Fly.
- Hosted login in place of the shared password.
- A dashboard: task success, tool error rate, steps per task, loop and retry counts, handoff rate, p50 and p95 latency, and cost per task.
- The release process above.

## Steps

1. **Week 14: state.** Fly Managed Postgres (the older unmanaged Fly Postgres is no longer supported) for state and checkpoints, and a restart test.
2. **Week 14: login.** Hosted identity provider, bound to the τ-bench user ID from M10.
3. **Week 14: dashboard.** Langfuse dashboards for the metrics above.
4. **Week 15: online evals.** Sampled traces scored by the M3 judge, with feedback linked.
5. **Week 15: releases.** Versioned config, shadow runs, Fly's canary strategy, rollback, and runbooks. A Fly rollback redeploys a previous image and leaves secrets, `fly.toml`, and database migrations as they are, so the runbook covers those three by hand.
6. **Optional:** compare your setup with a managed agent runtime on AWS on setup time, cost, and observability.

## Done when

`make check m=12` passes:

- A conversation resumes after the machine restarts mid-task.
- An unauthenticated request is rejected.
- A timed rollback drill returns the previous version in under the target you set.
- `notes/m12-readiness.md` holds a production readiness review in your own template covering evals, security, cost, on-call, rollback, and data handling.

**Test out:** none.

## Sources

**Core:** [12-factor agents](https://github.com/humanlayer/12-factor-agents) · Dex Horthy, HumanLayer · 2025 · 30 minutes, or the [17-minute talk](https://www.youtube.com/watch?v=8kMaTybvDUw). State, launch, pause, and resume, and the agent as a stateless reducer over stored events.

**Optional:**

- [Scaling managed agents: decoupling the brain from the hands](https://www.anthropic.com/research/managed-agents) · Anthropic · April 2026 · 10 minutes. The session as an append-only event log, which maps to an events table and resume after a crash.
- [LLM-as-a-judge in Langfuse](https://langfuse.com/docs/evaluation/evaluation-methods/llm-as-a-judge) · Langfuse · current · 10 minutes. Online evals on sampled production traffic.
- [Monitoring distributed systems](https://sre.google/sre-book/monitoring-distributed-systems/) · Google SRE book · 2016 · 25 minutes. The four golden signals.

**Reference:** Fly [Managed Postgres](https://docs.fly.io/postgres) ($4 a month on the Developer plan), [deploy strategies](https://docs.fly.io/launch/deploy), [rollback](https://docs.fly.io/blueprints/rollback-guide), and [secrets](https://docs.fly.io/apps/secrets). [FastAPI server-sent events](https://fastapi.tiangolo.com/tutorial/server-sent-events/) (native since 0.135). Langfuse [sessions](https://langfuse.com/docs/observability/features/sessions), [user feedback](https://langfuse.com/docs/observability/features/user-feedback), and [releases and versioning](https://langfuse.com/docs/observability/features/releases-and-versioning). [OpenTelemetry GenAI agent spans](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-agent-spans.md) (moved to its own repo in 2026). Durable runs beyond Postgres: the [Temporal AI cookbook](https://docs.temporal.io/ai/cookbook).

**Version notes:** Langfuse Cloud stopped running trace-level evaluators in November 2026, so online evals attach to observations, and the Python SDK v5 renamed the scores API. Tutorials built on `sse-starlette` predate FastAPI's native support.

## Outro

The agent is now a service with a release process. You have measured it on average traffic, and averages hide groups of customers it serves badly. M13 measures it by group, checks it against the regulations an airline answers to, and writes down what it should not be used for.
