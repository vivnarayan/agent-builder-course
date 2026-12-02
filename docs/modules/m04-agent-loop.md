# M4 Agent fundamentals: the loop, tools, and control flow

Weeks 5 to 6 · 20 hours · starts from `m03-done`

You write the agent loop yourself, give it the write tools behind a confirmation gate, and measure pass^1 and pass^3 against the simulated customer.

## Goals

By the end you can:

- Write a tool-calling loop in under 250 lines against the raw Anthropic API, with max-step and max-cost stop conditions.
- Design tool inputs and error messages the model can act on, and make every write idempotent.
- Enforce customer confirmation before any write in code, with the prompt as a second layer.
- Measure pass^k on the train split and explain from your traces why pass^3 lands below pass^1.
- Port the loop to LangGraph and pick one version with numbers on code size, debugging time, and pass rate.

## What changes in the agent

- A full loop replaces the single tool round.
- All 14 airline tools, including the writes: `book_reservation`, `cancel_reservation`, `update_reservation_flights`, `update_reservation_baggages`, `update_reservation_passengers`, and `send_certificate`.
- A confirmation gate, idempotency keys on every write, and stop conditions.
- The live agent runs the writes against its own copy of the airline database.

## Steps

1. **Week 5: the loop.** Model call, tool dispatch, results back to the model, repeat until a final answer or a stop condition.
2. **Week 5: tools.** Typed inputs, error messages written for the model to act on, idempotency keys on writes.
3. **Week 5: the gate.** Writes refuse to run unless the preceding customer turn confirmed that exact action. The SABER study on τ-bench airline found a wrong write step cuts the odds of task success by up to 92%, while a wrong read barely matters, so the gate sits on writes only.
4. **Week 5: measure.** Run the train split, read the failures, and tag them with your M3 taxonomy.
5. **Week 6: pass^3.** Three trials per task, and a note on which failures are consistent and which are random.
6. **Week 6: LangGraph port.** LangGraph 1.2 with a checkpointer and an interrupt before every write. A node reruns from the top when it resumes, so the idempotency from step 2 is what keeps a resumed write from running twice.
7. **Week 6: decide.** Compare lines of code, time to debug one failure, and pass rate, then keep one version.

## Done when

`make check m=4` passes:

- Train pass^1 beats `evals/baseline.json` by more than the M3 noise threshold.
- pass^3 on the train split is recorded.
- A test shows that no write runs without a confirmation in the preceding customer turn.
- A test shows that a replayed write with the same idempotency key changes the database once.
- `notes/m04-loop-decision.md` records the hand-written versus LangGraph decision with its numbers.

**Test out:** if you have written a tool-calling loop with retries and human approval from scratch, do weeks 5 steps 2 to 4 on your own loop, then week 6.

## Sources

**Core:** [Building effective agents](https://www.anthropic.com/research/building-effective-agents) · Erik Schluntz and Barry Zhang, Anthropic · December 2024 · 15 minutes. Workflows versus agents, the augmented-LLM loop, and tool interface design. The page notes the tooling has changed since 2024, and the patterns still hold.

**Optional:**

- [Writing effective tools for agents, with agents](https://www.anthropic.com/research/writing-tools-for-agents) · Anthropic · September 2025 · 15 minutes. Tool descriptions, namespacing, and an eval loop for tools.
- [SABER: small actions, big errors](https://arxiv.org/abs/2512.07850) · Cuadron et al. · November 2025 · 20 minutes for the abstract and results. Write steps decide airline task success, and verification before writes fixes it. It also released τ-Bench Verified.
- [LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) · LangChain docs · current · 20 minutes. The approval gate, resume, and why side effects before an interrupt must be idempotent.

**Reference:** [Build a tool-using agent](https://platform.claude.com/docs/en/agents-and-tools/tool-use/build-a-tool-using-agent) and [How tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works) (the stop reasons your loop handles), [LangGraph essentials](https://academy.langchain.com/courses/langgraph-essentials-python) (1 hour, free), [12-factor agents](https://github.com/humanlayer/12-factor-agents) (factors 7, 8, and 12). Papers to cite: [τ-bench](https://arxiv.org/abs/2406.12045) and [τ²-bench](https://arxiv.org/abs/2506.07982).

**Dropped from the original list:** OpenAI's practical guide (repeats the same patterns around its own SDK), Reflexion (SABER covers reflection before writes), Andrew Ng's Agentic AI course (10 hours, overlaps the build), and ReAct as reading (cited only).

**Version notes:** LangGraph 1.x deprecated `create_react_agent` in favor of `langchain.agents.create_agent`. Graph primitives, `interrupt()`, and checkpointers are unchanged.

## Outro

The agent now completes real tasks against the simulated customer. Its tools are Python functions called inside the same process, which means only your agent can use them and a bad tool description has no test. M5 moves the tools behind your own MCP server and adds those tests.
