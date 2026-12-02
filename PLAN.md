# Plan

The living record for this repo. Read it first when picking the work back up.

## Status on 2026-12-02

- The outline is approved: 16 modules (M0 to M15) and 5 electives, each with goals, agent changes, steps, a check, sources, and an outro.
- Sources were verified live on 2026-12-01 and 2026-12-02 by four research passes.
- `make docs-build` passes in strict mode. The site builds into `site/` and opens from `site/index.html`.
- Licenses are in: MIT for code, CC BY 4.0 for course text.
- Nothing is on GitHub yet.

## Decisions

- Capstone: airline customer-service agent on the τ-bench v2.0.0 airline domain. Train on 30 tasks, test once on 20 in M15.
- The agent calls the Anthropic SDK directly. LiteLLM runs the τ-bench user simulator and the M11 fallback.
- Claude Max covers Claude Code. The agent's API calls bill per token, and M0 measures the cost of one benchmark run.
- Hosting on Fly.io, tracing on Langfuse Cloud, fine-tuning with MLX on the Mac.
- Site: MkDocs Material, published to GitHub Pages once the repo exists.
- GitHub: public repo `agent-builder-course` under the `vivnarayan` account.
- Default mode: no solution code in the repo. The learner builds, Claude reviews PRs.

## Next steps

1. Settle the commit author for the public repo. The local git identity is `ai-rivendell` with its Gmail address, which would show in public commit history. The alternative is the GitHub noreply address for `vivnarayan`.
2. Create the repo with `gh repo create vivnarayan/agent-builder-course --public` (switch with `gh auth switch -u vivnarayan` first) and push `main`.
3. Add a GitHub Actions workflow that builds the site and deploys it to GitHub Pages.
4. Write M0 to M3 in full: step-by-step instructions, the accounts checklist, `make setup`, starter code, and `make check m=N` tests for each module.
5. Stay one or two modules ahead of the learner after that.

## Open questions

- Does the τ-bench NL judge run on a Claude model through LiteLLM, or does it need an OpenAI key? M0 answers this first.
- Does LiteLLM pass through adaptive thinking, effort, compaction, and cache controls? Unverified, which is why the agent uses the Anthropic SDK directly.
