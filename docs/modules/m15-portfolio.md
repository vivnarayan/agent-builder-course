# M15 Capstone review and portfolio

Week 18 · 10 hours · starts from `m14-done`

You run the exit bar on the 20 held-out test tasks and publish the agent, the numbers, and what you learned.

## Goals

By the end you can:

- Run the test split once with three trials and report pass^1 and pass^3 against the targets you set in M3.
- Present the agent in a public README with an architecture diagram, eval results, cost per task, a threat model summary, and a link to the system card.
- Explain one measured finding in a technical write-up, such as the multi-agent decision or the fine-tuning trade-off.
- Hand a team three reusable artifacts: a rubric for agent versus workflow versus no AI, an AI opportunity scoring sheet (value, feasibility, risk, eval readiness), and your production readiness review template.

## What changes in the agent

Nothing. The agent is frozen at `m14-done` for the test run.

## Steps

1. **Test run.** The 20 test tasks, three trials, once.
2. **README.**
3. **Demo video.** Five minutes.
4. **Write-up.**
5. **Leadership artifacts.**
6. **Retro.** What you would change and what you would test next.
7. **Optional:** submit your results to the [τ-bench leaderboard](https://taubench.com).

## Done when

`make check m=15` passes:

- `evals/test-results.json` holds the test split results with the commit they ran on.
- The README, video link, write-up, and artifacts are in the repo.

## Sources

**Core:** [How to write better with the why, what, how framework](https://eugeneyan.com/writing/writing-docs-why-what-how/) · Eugene Yan · 2021 · 12 minutes. The structure for the write-up.

**Optional:**

- [Building effective agents](https://www.anthropic.com/research/building-effective-agents) · Anthropic · December 2024 · 15 minutes (read in M4). The basis for the agent versus workflow rubric: one call first, a workflow for well-defined tasks, an agent for open-ended ones.
- [How to write design docs for machine learning systems](https://eugeneyan.com/writing/ml-design-docs/) · Eugene Yan · 2021 · 15 minutes, with a [template repo](https://github.com/eugeneyan/ml-design-docs).
- [A postmortem of three recent issues](https://www.anthropic.com/research/a-postmortem-of-three-recent-issues) · Anthropic · September 2025. A model for writing up what went wrong, for your retro.

## Outro

You have built, measured, secured, operated, and documented an agent, and every number in the README comes from a check anyone can rerun from your public repo. Pick two electives to extend it.
