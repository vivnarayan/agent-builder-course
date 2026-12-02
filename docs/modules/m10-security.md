# M10 Agent security and red teaming

Week 12 · 10 hours · starts from `m09-done`

You threat-model everything you have built, attack it, fix what breaks, and keep every attack in CI.

## Goals

By the end you can:

- Write a threat model listing, for each tool, the private data it touches, the untrusted inputs it reads, and the outbound channels it can use.
- Run an attack suite covering direct injection, indirect injection through retrieved documents and tool output, a poisoned MCP tool description, data exfiltration through a rendered link, reading another customer's reservation, a write without confirmation, and certificate abuse through `send_certificate`.
- Fix each successful attack with a control in code that limits what a compromised turn can do: customer identity bound on the server from the login session, least-privilege tool scopes, a cap on certificate amounts, and a link allowlist. A guardrail classifier on inputs and outputs is one more layer, because adaptive attacks have bypassed 12 published defenses at over 90% success.
- Run automated agent red teaming with promptfoo and add every successful attack to the suite.

## What changes in the agent

The fixes above. The customer's user ID comes from the session and never from model output.

## Steps

1. **Threat model.** Per tool, per channel.
2. **Attacks.** Write the suite, including the M6 injection test.
3. **Automated red teaming.** promptfoo's agent plugins, including cross-customer access and goal hijack. garak is optional because it scans the model and has no agent-level probes.
4. **Fixes.** One control per successful attack.
5. **Rerun.** The attack suite and the train split.

## Done when

`make check m=10` passes:

- `notes/m10-threat-model.md` exists, with attack success rate before and after.
- Zero attacks succeed, and the suite runs in CI.
- Train pass^1 stays within noise of M9.

**Test out:** none. Finish this before the agent takes real traffic.

## Sources

**Core:** [Agentic AI and security](https://martinfowler.com/articles/agentic-ai-security.html) · Korny Sietsma, martinfowler.com · October 2025 · 15 minutes. Ties the lethal trifecta (private data, untrusted content, an outbound channel) to concrete mitigations.

**Optional:**

- [The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) · Simon Willison · June 2025 · 7 minutes. Read first. His [exfiltration attacks tag](https://simonwillison.net/tags/exfiltration-attacks/) covers the rendered-link attack with 2026 cases.
- [Designing AI agents to resist prompt injection](https://openai.com/index/designing-agents-to-resist-prompt-injection/) · OpenAI · March 2026 · 6 minutes. Constrain impact over filtering inputs, with refund caps as its own example.
- [Design patterns for securing LLM agents against prompt injections](https://simonwillison.net/2025/Jun/13/prompt-injection-design-patterns/) · Simon Willison · June 2025 · 15 minutes. The readable summary of the six patterns paper (arXiv 2506.08837), CaMeL-style code-then-execute included.

**Reference:** [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/top-10-for-agentic-applications-2026/) (skim ASI01 to ASI03), [OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/), [promptfoo agent red teaming](https://www.promptfoo.dev/docs/red-team/agents/), [Llama Prompt Guard 2](https://huggingface.co/meta-llama/Llama-Prompt-Guard-2-22M) for injection detection, [The attacker moves second](https://arxiv.org/abs/2510.09023) on why classifiers are one layer. Practice: [Gandalf: Agent Breaker](https://play.lakera.ai/agent-breaker).

**Changed from the original list:** both OWASP lists have 2026 editions, Gandalf moved to its agent version, Llama Guard 4 checks content safety and Prompt Guard 2 is the injection detector, and garak moved to optional.

## Outro

Every control you added costs tokens or latency, and the agent now runs a classifier, a router, and sometimes a reasoning model on each turn. Record cost per successful task on the train split in `notes/costs.md`. M11 cuts that number in half.
