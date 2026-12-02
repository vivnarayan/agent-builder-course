# M13 Responsible AI and governance

Week 16 · 10 hours · starts from `m12-done`

You measure whether the agent serves every customer group equally, check its behavior against US airline regulation, and document its limits.

## Goals

By the end you can:

- Run slice evals by language (τ-bench's Spanish language pack), disability-related requests, and reading level, and flag any gap over 5 points.
- Compare the τ-bench airline policy and your agent's behavior with the rules a US airline agent answers to, list each conflict, and record how the agent resolves it: the DOT refund rule (automatic refunds within 7 business days for card payments), the Air Carrier Access Act rules on accessible reservation services, the 2024 federal requirement that customers can always reach a live agent for free, and the EU AI Act's duty to tell customers they are talking to an AI (in force since August 2, 2026) if the agent serves EU customers.
- Keep a risk register mapped to the NIST AI 600-1 risk categories, with an owner and a mitigation for each risk.
- Publish a system card for the agent and a datasheet for your scenario data.

## What changes in the agent

Fixes for any slice gap over 5 points, and the conflict resolutions from the policy review.

## Steps

1. **Slices.** The Spanish pack, 20 written scenarios with disability-related requests, and reading-level variants of train tasks.
2. **Policy review.** Policy against regulation, conflict by conflict.
3. **Risk register.**
4. **System card and datasheet.**

## Done when

`make check m=13` passes:

- Slice evals run in CI and report the gap per slice.
- `notes/m13-policy-conflicts.md` lists each conflict and its resolution.
- The risk register, system card, and datasheet exist in `docs/governance/`.

**Test out:** if you have written a risk assessment for a launched AI product, do steps 1 and 2.

## Sources

**Core:** [NIST AI 600-1, Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) · NIST · July 2024 · 50 minutes for section 2 plus a skim of the action tables. Its 12 risk categories are the rows of your risk register.

**Optional:**

- [Model cards for model reporting](https://arxiv.org/abs/1810.03993) · Mitchell et al. · 2018 · 30 minutes. The template behind the system card.
- [τ-Multilingual](https://arxiv.org/abs/2609.35820) · Sierra · September 2026 · 30 minutes. Language slices on this benchmark: Spanish lands within 3.2 points of English, which sets your expectation for step 1.
- [Claude Sonnet 5.5 system card](https://www.anthropic.com/claude-sonnet-5-5-system-card) · Anthropic · September 2026 · 30 minutes for the summary and agentic safety sections. A current frontier example.

**Regulation:** [49 U.S.C. § 42307](https://www.law.cornell.edu/uscode/text/49/42307) (live-agent access), [14 CFR 382.43](https://www.law.cornell.edu/cfr/text/14/382.43) (accessible websites and reservation services), [14 CFR 260.6](https://www.law.cornell.edu/cfr/text/14/260.6) (refunds), the [July 7, 2026 notice](https://www.govinfo.gov/content/pkg/FR-2026-07-07/html/2026-13675.htm) extending the renumbered-flight enforcement pause to July 7, 2027, and the [EU AI Act summary](https://artificialintelligenceact.eu/high-level-summary/) and [timeline](https://artificialintelligenceact.eu/implementation-timeline/) after the 2026 Digital Omnibus. No DOT guidance on AI chatbots exists as of December 2026.

**Reference:** [NIST AI RMF 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) and [Datasheets for datasets](https://arxiv.org/abs/1803.09010).

**Dropped from the original list:** the health sources (FDA, HIPAA, CHAI), replaced by the airline rules above, and ISO/IEC 42001 (paywalled).

## Outro

The agent is measured, documented, and checked against regulation. One component still runs on a hosted frontier model for a narrow job: the triage classifier from M2, which runs on every turn. M14 tests whether a small model you train yourself does that job at lower cost and latency.
