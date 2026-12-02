# Plan

The living record for this repo. Read it first when picking the work back up.

## Status on 2026-12-02

- The outline is approved: 16 modules (M0 to M15) and 5 electives, each with goals, agent changes, steps, a check, sources, and an outro.
- Sources were verified live on 2026-12-01 and 2026-12-02 by four research passes.
- `make docs-build` passes in strict mode. The site builds into `site/` and opens from `site/index.html`.
- Licenses are in: MIT for code, CC BY 4.0 for course text.
- Public at https://github.com/vivnarayan/agent-builder-course. The site deploys to https://vivnarayan.github.io/agent-builder-course/ on every push to `main`.

## Decisions

- Capstone: airline customer-service agent on the τ-bench v2.0.0 airline domain. Train on 30 tasks, test once on 20 in M15.
- The agent calls the Anthropic SDK directly. LiteLLM runs the τ-bench user simulator and the M11 fallback.
- No spend beyond Claude Max (decided 2026-12-02). Max covers Claude Code, and the agent's API calls come out of the $100 a month of API credits Max includes. With no purchased credits and auto-reload off, requests stop at $100.
- Everything runs locally: uvicorn on the Mac and Tailscale Funnel for an optional public URL. Claude Haiku 5.5 is the τ-bench user simulator and communicate judge, paid from the credits (Vivek's call 2026-12-02, after `qwen3.5:9b` on Ollama failed to finish one task in 14 minutes at the default 4,096-token context). Scores are comparable across modules, not with the leaderboard.
- Tracing on Langfuse Cloud Hobby ($0). Self-hosting Langfuse needs 7 containers and about 16 GB, too heavy for the 16 GB Mac.
- Fine-tuning with MLX on the Mac.
- Two repos: this public course repo holds docs, `checks/` (the `course-check` package), and `starter/`. The learner's code lives in a private `airline-agent` repo that copies `starter/` and pins `course-checks` to a course tag (`m00`, `m01`, ...).
- Site: MkDocs Material on GitHub Pages.
- GitHub: public repo `agent-builder-course` under the `vivnarayan` account.
- Default mode: no solution code in the repo. The learner builds, Claude reviews PRs.
- Commit author: `vivnarayan` with the GitHub noreply address, set in this repo's local git config.

## Next steps

1. M0 is live and tagged `m00` (2026-12-02), with `starter/` and `checks/src/course_checks/m00`. Not yet run against a live service or Langfuse: the first real `make check m=0` is the test of the trace lookup.
2. Write M1 to M3 the same way: page, starter changes if any, and `checks/.../mNN`.
3. Rework the modules that still assume Fly.io when their turn comes: M5 (remote MCP server), M6 (Postgres in production), M12 (Postgres, canary, rollback), M14 (serving the fine-tuned model). The index exit bar line "Deployed behind auth" needs the same pass.
4. Stay one or two modules ahead of the learner after that.

## Open questions

- Answered 2026-12-02: airline scoring needs no OpenAI key. All 50 airline tasks score on DB plus COMMUNICATE, so the NL-assertion judge never runs, and `--communicate-judge` and `--user-llm` take any LiteLLM model.
- τ-bench v2.0.0 breaks on Python 3.13 (`audioop`), so the starter pins 3.12.
- Does LiteLLM pass through adaptive thinking, effort, compaction, and cache controls? Unverified, which is why the agent uses the Anthropic SDK directly.
