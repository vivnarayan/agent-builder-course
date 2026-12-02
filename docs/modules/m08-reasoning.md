# M8 Reasoning and test-time compute

Week 10 · 10 hours · starts from `m07-done`

You measure where extra reasoning pays for itself on the hardest tasks and ship a router that spends it only there.

## Goals

By the end you can:

- Explain adaptive thinking (Claude 5 models decide per request whether to think) and the effort parameter (low, medium, high, xhigh, max), and why the older fixed thinking budget no longer applies.
- Compare low, medium, and high effort, self-consistency with five samples, plan-then-execute, and a verifier that checks each write against the policy before it commits, on the 15 hardest train tasks.
- Plot pass rate against cost and p95 latency for each approach, and ship an escalation rule in code that starts each turn at low effort and raises it only where your chart says it pays.
- Point to traces where more reasoning did not help and say why.

## What changes in the agent

A router raises effort, or calls the verifier, on requests that match your rule. It changes effort per message so the prompt cache survives, because a change to the request-level effort setting invalidates the cache.

## Steps

1. **Approaches.** Implement the approaches behind one interface.
2. **Run.** All five on `evals/hard.yaml` with three trials.
3. **Chart.** Pass rate against cost and p95 latency.
4. **Rule.** Write the escalation rule from the chart and the traces.
5. **Check.** Run the full train split with the router on.

## Done when

`make check m=8` passes:

- `notes/m08-reasoning.md` has the trade-off chart and the rule.
- Router tests cover each escalation path.
- Train pass^1 rises or holds, at a cost per task inside your budget.

**Test out:** if you have measured reasoning effort against cost and accuracy on your own task, do steps 4 and 5.

## Sources

**Core:** [Steering thinking](https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost) · Anthropic docs · current · 15 minutes plus code. Adaptive thinking, effort levels, per-message steering, and cost bounds: the API your agent calls.

**Optional:**

- [Effort](https://platform.claude.com/docs/en/build-with-claude/effort) · Anthropic docs · 15 minutes. Levels, defaults per model, and how effort changes tool-call behavior.
- [Why we think](https://lilianweng.github.io/posts/2025-05-01-thinking/) · Lilian Weng · May 2025 · 40 minutes. The clearest map of parallel sampling, sequential revision, and trained reasoning.
- [What effort level should I choose?](https://arxiv.org/abs/2610.34491) · Sun et al. · October 2026 · 30-minute skim. Top effort costs up to 42x the lowest on easy tasks, and the paper recommends starting low and escalating after a verified failure.
- [Self-consistency](https://arxiv.org/abs/2203.11171) · Wang et al. · 2022 · 15 minutes for the abstract and method. Read with [Cost-of-Pass](https://arxiv.org/abs/2504.13359), which finds majority voting rarely pays for itself.

**Dropped from the original list:** Raschka's "Understanding reasoning LLMs" and DeepSeek-R1 (both cover training reasoning models, which this course does not do), and Snell et al. (its idea now ships inside adaptive thinking). The extended thinking docs page is marked legacy.

## Outro

The single agent is now as good as routing makes it. M9 tests the other common answer to hard tasks, splitting the agent into specialists, and keeps it only if it beats this version.
