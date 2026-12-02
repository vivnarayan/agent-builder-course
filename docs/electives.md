# Electives

Week 19 onward · 10 hours each · pick 2 · each starts from `m15-done`

Each elective extends the same agent and ends with its own check.

## E1 Voice and realtime agents

A voice front end for the agent that handles interruptions. You measure voice-to-voice latency and run τ-bench's voice benchmark on the airline domain. Claude has no speech-to-speech model, so the Claude version chains speech-to-text, your agent, and text-to-speech through Pipecat or LiveKit.

- **Core:** [Voice agents guide](https://developers.openai.com/api/docs/guides/voice-agents) · OpenAI · 10 minutes. Full duplex, speech-to-speech, and chained pipelines compared, and why latency, interruptions, and task outcome get measured separately.
- **Optional:** [τ-Voice](https://arxiv.org/abs/2603.13686) · Sierra · March 2026 · 30 minutes. Voice agents keep 30% to 45% of their text pass rate on τ-bench.
- **Reference:** [Pipecat Anthropic service](https://docs.pipecat.ai/api-reference/server/services/llm/anthropic) and [LiveKit Anthropic plugin](https://docs.livekit.io/agents/models/llm/anthropic/).

## E2 Generative UI and agent front ends

Flight options, seat choices, and confirmations rendered as structured components from tool results, plus an eval that checks the interface state matches the agent state.

- **Core:** [MCP Apps](https://modelcontextprotocol.io/extensions/apps/overview) · MCP project · January 2026 · 10 minutes. Tools that return interfaces rendered in sandboxed frames, supported in Claude and VS Code.
- **Optional:** [AG-UI overview](https://docs.ag-ui.com/introduction) · 10 minutes. How AG-UI, A2UI, and MCP Apps relate.
- **Version notes:** OpenAI's Apps SDK is now called [Plugins](https://developers.openai.com/plugins). The Vercel AI SDK is on v7 and its generative UI page still references v5.

## E3 Computer use and browser agents

An agent that rebooks through a mock airline website with no API. You compare its success rate and cost per task with the API path.

- **Core:** [Computer use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) · Anthropic · current · 30 minutes for the overview and security sections. The current tool version is out of beta on the Claude 5.5 family.
- **Optional:** [Playwright MCP](https://github.com/microsoft/playwright-mcp) · Microsoft · 10 minutes. Browser control from the accessibility tree, with its own warning that it is no security boundary.
- **Reference:** [Browser Use open-source quickstart](https://docs.browser-use.com/open-source/quickstart).

## E4 Multimodal and document understanding

Field extraction from boarding passes and baggage receipts into typed fields, with field-level accuracy evals. Boarding-pass barcodes use the PDF417 format, so a barcode library reads them and the model handles the printed text.

- **Core:** [Vision](https://platform.claude.com/docs/en/build-with-claude/vision) · Anthropic · current · 30 minutes. Image limits, token costs, and practices.
- **Optional:** [Using vision with tools](https://github.com/anthropics/claude-cookbooks/blob/main/tool_use/vision_with_tools.ipynb) · Anthropic cookbook · October 2026 · 10 minutes. Structured fields from an image through a tool schema.

## E5 Reinforcement learning on agent tasks

Train a small model on airline tasks through τ-bench's gymnasium interface with the task outcome as the reward, and compare it with your prompted agent. Expect a rented GPU for anything above 1.7B parameters.

- **Core:** [τ-bench gym README](https://github.com/sierra-research/tau2-bench/tree/main/src/tau2/gym) · Sierra · current · 12 minutes. Agent and user environments, the step and reward loop, and train and test splits. Its examples still use old model names.
- **Optional:** [OpenEnv integration in TRL](https://huggingface.co/docs/trl/en/openenv) · Hugging Face · 25 minutes. Multi-turn GRPO over a stateful environment: a 1.7B model went from 0 of 30 Wordle wins to 20 of 30 after fine-tuning plus GRPO.
