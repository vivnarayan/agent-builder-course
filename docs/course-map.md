# Course map

The agent goes live in week 1 and grows every week after: Part 1 gives it a model, read-only tools, and an eval harness, Part 2 makes it act, and Part 3 makes it safe, cheap, and operable.

```mermaid
flowchart LR
  subgraph P1["Part 1: Foundations, weeks 1 to 4"]
    M0["M0 live skeleton"] --> M1["M1 model chosen"] --> M2["M2 triage and read tools"] --> M3["M3 eval harness and CI gate"]
  end
  subgraph P2["Part 2: The agent core, weeks 5 to 11"]
    M4["M4 loop and write tools"] --> M5["M5 tools over MCP"] --> M6["M6 rules search"] --> M7["M7 context and memory"] --> M8["M8 reasoning router"] --> M9["M9 multi-agent decision"]
  end
  subgraph P3["Part 3: Production, weeks 12 to 18"]
    M10["M10 attack suite"] --> M11["M11 cost cut"] --> M12["M12 operations"] --> M13["M13 governance"] --> M14["M14 fine-tuned triage"] --> M15["M15 test split and portfolio"]
  end
  M3 --> M4
  M9 --> M10
```

## What each module adds

| Week | Module | What changes in the agent | Done when |
|---|---|---|---|
| 1 | [M0 Setup and a live skeleton](modules/m00-setup.md) | One model call with the policy as the system prompt, served locally behind a password, every call traced | The service answers and its trace shows in Langfuse |
| 2 | [M1 How LLMs work](modules/m01-llms.md) | Default and local models picked from a model card | The live agent runs the model the card picked |
| 3 | [M2 Prompting and tool calling](modules/m02-prompting-tools.md) | Typed triage of every request, four read-only tools | Reservation lookups match the database |
| 4 | [M3 Evals](modules/m03-evals.md) | Eval harness, baseline, CI gate, exit-bar targets | A planted regression fails CI |
| 5 to 6 | [M4 Agent fundamentals](modules/m04-agent-loop.md) | Hand-written loop, all 14 tools, confirmation gate | Train pass rate beats the M3 baseline |
| 7 | [M5 MCP](modules/m05-mcp.md) | Tools served from your own MCP server with OAuth | M4 results hold over MCP |
| 8 | [M6 Retrieval](modules/m06-retrieval.md) | Search over DOT passenger rules with citations | Faithfulness score in CI |
| 9 | [M7 Context and memory](modules/m07-context-memory.md) | Compaction, trimmed tool results, cache-friendly prompts, traveler preferences | Long-conversation pass rate recovers |
| 10 | [M8 Reasoning](modules/m08-reasoning.md) | A router that sends hard requests to a reasoning model | Pass rate up at a cost you set |
| 11 | [M9 Multi-agent](modules/m09-multi-agent.md) | Specialists, kept only if they win on pass^3 | Decision memo merged and applied |
| 12 | [M10 Security](modules/m10-security.md) | Fixes for every successful attack | Zero successful attacks in CI |
| 13 | [M11 Cost](modules/m11-cost.md) | Caching, routing, retries, fallback | Cost per successful task down 50% |
| 14 to 15 | [M12 Operations](modules/m12-operations.md) | Durable state, real auth, online evals, canary, rollback | A timed rollback drill passes |
| 16 | [M13 Governance](modules/m13-governance.md) | Slice evals, system card, risk register | Slice gaps reported in CI |
| 17 | [M14 Post-training](modules/m14-post-training.md) | Fine-tuned small triage model, if it wins | Go or no-go applied |
| 18 | [M15 Portfolio](modules/m15-portfolio.md) | Nothing new: the final test run | Test split results published |
| 19 onward | [Electives](electives.md), pick 2 | Voice, generative UI, computer use, documents, or RL | Each elective's check |

## Exit bar

You set the numeric targets in M3, after you measure a baseline, and you test against them once, in M15.

- pass^1 and pass^3 on the 20 held-out test tasks at or above your M3 targets. pass^3 is the share of tasks the agent passes on all three of three runs.
- Zero successful attacks from your M10 suite.
- Cost per successful task and p95 latency per turn on a live dashboard, against your M11 targets.
- Deployed behind auth, with tracing, a CI eval gate, and one-command rollback.

## How the modules connect

- **Tags.** You end each module with `git tag mNN-done`. The next module's first step checks out from that tag.
- **Tests accumulate.** `make check` with no module number runs every check up to the current module. A later module that breaks an earlier check is not done.
- **Every outro names a hand-off.** Each module ends by naming the file, number, or decision the next module starts from.
- **Comparison modules change the agent.** M1, M8, M9, and M14 each end with a decision applied in code, so no module ends in a memo alone.
