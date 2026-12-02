# M3 Evals as an engineering discipline

Week 4, then every week · 10 hours · starts from `m02-done`

You build the eval harness every later module reports through, measure the baseline, and turn on a CI gate that blocks any pull request that lowers the pass rate.

## Goals

By the end you can:

- Read 100 traces, write one note per failure (open coding), and group the notes into a failure taxonomy (axial coding).
- Catch every rule-checkable failure with a code assertion, and the rest with an LLM judge whose true positive and true negative rates both reach 90% against your own labels.
- Run the 30 train tasks through τ-bench with your agent and report pass^1 with a confidence interval.
- Set the CI gate threshold from measured run-to-run noise, and explain why a 2-point gate on 30 tasks would fail on noise alone (one task is 3.3 points).

## What changes in the agent

Behavior stays the same. The repo gains `evals/` (the harness, golden sets, and judge), an adapter that plugs your agent into τ-bench, a CI eval job, and `evals/targets.yaml` with the exit-bar targets.

## Steps

1. **Traces.** Pull 100 traces from Langfuse, from the live agent and from scripted conversations. Open coding, then axial coding, with a count per category.
2. **Code assertions.** A pytest assertion for every failure a rule can catch.
3. **Judge.** One LLM judge for a failure rules cannot catch, such as the agent stating a policy the policy document does not contain. Label 100 outputs, report true positive and true negative rates, and revise the judge until both reach 90%.
4. **Adapter.** Wrap your agent as a τ-bench `HalfDuplexAgent` so `tau2 run` can drive it against the simulated customer.
5. **Baseline and noise.** Run the train split three times. Record pass^1, the spread between runs, and a confidence interval.
6. **CI gate.** Pull requests run the cheap suites (classifier, assertions, judge) and a sampled set of train tasks. The full train split runs nightly. The gate threshold comes from step 5.
7. **Targets.** Write the exit-bar targets into `evals/targets.yaml`.
8. **Optional contrast.** Run Claude Code's `/claude-api build-eval` on the same traces and compare what it builds with your judge. Hamel Husain's review of those commands explains what to look for.

## Done when

`make check m=3` passes:

- `notes/m03-taxonomy.md` lists failure categories with counts.
- The judge agreement report shows true positive and true negative rates of at least 90% on 100 labels.
- `evals/baseline.json` holds train pass^1 with its interval and run-to-run spread.
- CI fails a pull request that carries a deliberately broken prompt.
- `evals/targets.yaml` holds the exit-bar targets.

**Test out:** none. Every later module reports results through this harness.

## Sources

**Core:** [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) · Anthropic · January 2026 · 25 minutes. Tasks, trials, graders, reading transcripts, calibrating model graders, and pass@k versus pass^k, with τ-bench as an example.

**Optional:**

- [AI evals: everything you need to know](https://hamel.dev/blog/posts/evals-faq/) · Hamel Husain and Shreya Shankar · September 2026 · 30 minutes for the sections on error analysis, trusting automated evals (true positive and true negative rates), CI, and agent workflows. Fills what the core source leaves out: open and axial coding.
- [Using LLM-as-a-judge for evaluation](https://hamel.dev/blog/posts/llm-judge/) · Hamel Husain · updated September 2026 · 30 minutes. Binary pass or fail, critique shadowing, and judge validation.
- [Who validates the validators?](https://arxiv.org/abs/2404.12272) · Shankar et al. · 2024 · 16 pages. Criteria drift and aligning judges with human grades.

**Reference:** [Inspect AI](https://inspect.aisi.org.uk/tutorial.html) for a second harness, [How to use decision models for evals](https://hamel.dev/blog/posts/decision-model-evals/) (classifiers as cheaper judges, tested on traces from a booking agent), and Hamel's [review of Claude Code's eval commands](https://hamel.dev/blog/posts/claude-auto-evals/) for step 8. Paid: the [AI evals for engineers and PMs](https://maven.com/parlance-labs/evals) cohort.

**Dropped from the original list:** "Your AI product needs evals" and "A field guide to rapidly improving AI products" (the FAQ supersedes both), Eugene Yan's task-specific evals post (it covers summarization and translation metrics), and Chip Huyen chapters 3 and 4 (paid). Eugene Yan's LLM-evaluator survey stays as stretch reading.

## Outro

From here on, every module reports through this harness and no change merges unless the gate passes. The baseline has a ceiling: 13 of the 30 train tasks end in a write (a cancellation, rebooking, bag change, or certificate), so an agent without write tools passes at most 17 of 30 (56.7%). M4 gives it the write tools and a real loop, and its first job is to beat `evals/baseline.json`.
