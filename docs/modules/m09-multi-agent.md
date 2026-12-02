# M9 Multi-agent systems

Week 11 · 10 hours · starts from `m08-done`

You build two multi-agent designs, measure them against the single agent, and keep whichever wins on pass^3 at a cost you accept.

Current evidence points one way for this task: airline service is sequential and tool-heavy, and 2026 studies (Kim et al., Tran and Kiela) find multi-agent designs lose on that kind of work, with a read-only verifier as the pattern that holds up. You test that claim on your own agent before you accept it.

## Goals

By the end you can:

- Build two multi-agent versions: handoffs between triage, changes, and refunds specialists, and the single agent plus a read-only verifier subagent with a clean context.
- Run both against the single agent on the train split with three trials.
- Tag multi-agent failures with the MAST taxonomy (multi-agent system failure taxonomy).
- Write the decision memo and apply it in code, deleting the losing design.

## What changes in the agent

Either the specialists merge in, or the single agent stays and the experiment's code is deleted. The memo records which and why.

## Steps

1. **Handoff version.** Control passes between specialists, and only one agent writes at a time.
2. **Verifier version.** The single agent proposes each write, and a verifier subagent with only the policy and the proposed action approves or rejects it.
3. **Run.** Both versions and the single agent, three trials each.
4. **Failures.** Tag with MAST and compare with your M3 taxonomy.
5. **Decide and apply.**

## Done when

`make check m=9` passes:

- `notes/m09-decision.md` has pass^1, pass^3, cost per task, and p95 latency for all three designs.
- The repo contains one design.

**Test out:** if you have compared single and multi-agent designs on the same eval set, do steps 3 to 5 with one multi-agent version.

## Sources

**Core:** [Building multi-agent systems: when and how to use them](https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them) · Cara Phillips, Anthropic · January 2026 · 17 minutes. The 3x to 10x token overhead, a decision test, the verifier pattern, and the failure modes of handoffs.

**Optional:**

- [Multi-agents: what's actually working](https://cognition.com/blog/multi-agents-working) · Walden Yan, Cognition · April 2026 · 10 minutes. Cognition's update to its 2025 "Don't build multi-agents": one writer, with reviewers and helpers around it.
- [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) · Anthropic · June 2025 · 15 minutes. The case where multi-agent pays: +90.2% over a single agent at 15x the tokens of chat.
- [Why do multi-agent LLM systems fail?](https://arxiv.org/abs/2503.13657) · Cemri et al. · 2025 · 45 minutes. The MAST taxonomy (14 failure modes), with an LLM-judge notebook in the [MAST repo](https://github.com/multi-agent-systems-failure-taxonomy/MAST).

**Reference:** [LangChain multi-agent patterns](https://docs.langchain.com/oss/python/langchain/multi-agent) and [OpenAI Agents SDK orchestration](https://openai.github.io/openai-agents-python/multi_agent/) for agents-as-tools versus handoffs. Evidence for step 5: [Kim et al. 2026](https://arxiv.org/abs/2512.08296) and [Tran and Kiela 2026](https://arxiv.org/abs/2604.02460).

**Changed from the original list:** Cognition's 2025 post now reads only alongside its 2026 follow-up, and the old LangGraph multi-agent URL redirects to the LangChain docs.

## Outro

The agent's architecture is now settled by data. It reads untrusted text, holds customer data, and can issue refund certificates, which makes it worth attacking. M10 attacks it.
