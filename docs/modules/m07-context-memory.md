# M7 Context engineering and memory

Week 9 · 10 hours · starts from `m06-done`

You measure how the pass rate falls as conversations grow, recover it with compaction, trimming, and caching, and add traveler preferences the customer can view and delete.

## Goals

By the end you can:

- Build 20 long scenarios by chaining train tasks (25 or more turns, two or more reservations, a change of plan mid-conversation) and plot pass rate against context length.
- Add compaction and tool-result trimming, and report pass rate and tokens per task before and after.
- Order the prompt so the static parts cache, and report the cache hit rate.
- Store traveler preferences (seat, cabin, payment method) that the customer can view and delete, with a test that deleted preferences never reach the context again.

## What changes in the agent

- Old turns get summarized past a token threshold.
- Large tool results (reservation records and flight searches) get trimmed to the fields the model uses.
- The prompt puts static content first for cache hits.
- A preferences store with view and delete.

## Steps

1. **Long scenarios.** Chain train tasks into 20 long conversations with the simulated customer.
2. **Measure.** Pass rate and tokens per task against context length.
3. **Fixes.** Write your own compaction first, then compare it with Claude's server-side compaction (in beta), and add trimming, retrieval at the moment of need in place of preloading, and cache-friendly prompt order (tools, then system, then messages).
4. **Memory.** The preferences store built on Claude's memory tool, mapped to per-customer storage, and the deletion test.
5. **Remeasure.** Long scenarios and the train split.

## Done when

`make check m=7` passes:

- `notes/m07-context.md` has pass rate and tokens per task on long scenarios, before and after.
- The cache hit rate meets your target.
- The deletion test passes.
- Train pass^1 stays within noise of M6.

**Test out:** if your agent already compacts context and has a tested memory store, do steps 1, 2, and 4.

## Sources

**Core:** [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) · Anthropic · September 2025 · 15 minutes. Compaction, tool-result clearing, just-in-time retrieval, note-taking, and sub-agents.

**Optional:**

- [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) · Claude docs · current · 20 minutes. Prefix order, breakpoints, time-to-live settings, and what invalidates the cache.
- [Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool) · Claude docs · current, out of beta · 20 minutes. View, create, and delete over a directory you map to per-customer storage.
- [The components of agent memory](https://www.anthropic.com/engineering/components-of-agent-memory) · Lance Martin, Anthropic · November 2026 · 14 minutes. Salience, offline consolidation, and keeping the always-loaded layer small.

**Reference:** [Compaction](https://platform.claude.com/docs/en/build-with-claude/compaction) and [context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing) (both beta), [Context rot](https://www.trychroma.com/research/context-rot) (read in M1), and LangGraph [memory](https://docs.langchain.com/oss/python/concepts/memory) if you kept the LangGraph version in M4.

**Changed from the original list:** "Lost in the middle" and MemGPT became citations only, because Context rot and the memory tool cover them for this build. Agent skills is a bonus skim.

## Outro

Long conversations no longer sink the pass rate. The tasks that still fail are the hard ones: multi-step changes where one wrong calculation breaks the booking. Pick the 15 hardest train tasks from your traces and list them in `evals/hard.yaml`. M8 tests whether extra reasoning fixes them at a price you accept.
