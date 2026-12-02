# M11 Inference cost and performance

Week 13 · 10 hours · starts from `m10-done`

You cut cost per successful task by at least 50% from the M10 number at the same pass rate, and make the agent survive provider failures.

## Goals

By the end you can:

- Report cost and latency per turn and per successful task in Langfuse.
- Apply prompt caching, a small-model router that falls back to a larger model on low confidence, parallel tool calls, streaming, and output length limits, and attribute the savings to each.
- Add retries with jittered backoff, a circuit breaker, and provider fallback through LiteLLM, tested by injecting rate-limit errors and timeouts.
- Run eval sweeps through a batch API at batch pricing.

## What changes in the agent

The cost controls and the failure handling above, plus cost and latency targets in `evals/targets.yaml`.

## Steps

1. **Instrument.** Cost and latency per turn and per successful task.
2. **Cut.** One change at a time, measured after each.
3. **Failure handling.** Retries, circuit breaker, fallback, and fault injection tests.
4. **Batch evals.** Move the nightly train run to a batch API.
5. **Optional:** serve an open-weights model on a rented GPU and compare.

## Done when

`make check m=11` passes:

- Cost per successful task is at least 50% below the M10 number.
- Train pass^1 stays within noise of M10.
- p95 latency per turn is recorded against its target.
- The fault injection tests pass.

**Test out:** if you have shipped caching and routing behind an eval-checked quality bar, do steps 1, 3, and 4.

## Sources

**Core:** [Reducing cost and improving performance with Claude Platform](https://claude.com/blog/reducing-cost-and-improving-performance-with-claude-platform) · Lance Martin, Anthropic · September 2026 · 16 minutes. Cache hit rate, effort sweeps, and eval-driven cuts, with a 73% cost cut on τ²-bench retail.

**Optional:**

- [Cost optimization on the Claude API](https://platform.claude.com/cookbook/cost-optimization-cost-optimization) · Ben Lehrburger · August 2026 · notebook. Cost per task against an eval baseline, one change at a time ($0.29 to $0.05 per task in the worked example). A full run costs approximately $40 in credits by the author's estimate, so run selected cells.
- [Timeouts, retries, and backoff with jitter](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter) · Marc Brooker · 2019 · 10 minutes. Retry limits, jitter, and the case against circuit breakers you cannot test.
- [LiteLLM fallbacks](https://docs.litellm.ai/docs/proxy/reliability) · LiteLLM docs · current · 25 minutes. Fallbacks, retries, cooldowns, and timeouts.

**Reference:** Anthropic [prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) and [batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing) (50% off), and [Optimizing for cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence).

**Dropped from the original list:** FrugalGPT and RouteLLM (cascades get explained inline, and the RouteLLM repo has not changed since August 2024), Chip Huyen chapter 9 (paywalled and model-level), and Brooker's 2015 post (replaced by his 2019 article).

## Outro

The agent is cheap enough to run and survives a provider outage. Its deployment is still the week-1 setup: one machine, a shared password, and no way to roll back a bad prompt. M12 turns it into a service you can operate.
