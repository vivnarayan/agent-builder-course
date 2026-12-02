# M1 How LLMs work at builder depth

Week 2 · 10 hours · starts from `m00-done`

You measure the mechanics that set cost, latency, and variance on your own agent's traffic, then pick the model the agent runs on from those numbers.

## Goals

By the end you can:

- Explain tokenization, the KV cache (the stored attention keys and values that make each new token cheaper), time to first token (TTFT) versus output tokens per second, and why output tokens cost more than input tokens, using measurements from your agent.
- Measure how much answers vary across repeated runs and at the sampling settings your models expose.
- Show how accuracy changes when the policy sits at the start of a long context versus buried in the middle.
- Pick a default model and a local development model, with a model card behind the choice.

## What changes in the agent

`config/models.yaml` names the default model and the local development model. The agent reads its model from that file, and the trace shows which one answered.

## Steps

1. **Tokens.** Count the tokens in the policy and in a sample conversation with Anthropic's token counting API and with a Hugging Face tokenizer. Explain the difference.
2. **Latency and cost per call.** Record TTFT and output tokens per second from streaming responses, and cost from each response's usage fields.
3. **Variance.** Run 20 airline questions five times each and measure how often the answers agree.
4. **Long context.** Place the policy at the start of the prompt, then after 50K tokens of reservation records, and compare accuracy on the same 20 questions.
5. **Model card.** Compare two hosted Claude tiers and one local open-weights model on quality across the 20 questions, p50 latency, and cost per 1K requests.

## Done when

`make check m=1` passes:

- `notes/m01-model-card.md` has quality, p50 latency, and cost per 1K requests for three models on the same 20 prompts.
- `config/models.yaml` sets the default, and a live request's trace shows that model.
- The variance and long-context results are committed as CSV files next to the scripts that produced them.

**Test out:** if you can explain the four mechanics in the first goal without notes, do steps 5 and the config change only.

## Sources

**Core:** [Deep dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI), the first hour only (00:00 to 1:01:06) · Andrej Karpathy · February 2025 · 61 minutes. Pretraining data, tokenization, sampling, and base versus post-trained models. The fundamentals hold up. His tour of then-current models has aged, and the video skips serving costs, which the next source covers.

**Optional:**

- [LLM inference handbook: foundations](https://handbook.modular.com/llm-inference-basics/) · Modular · current · 35 minutes. Prefill versus decode, the KV cache, TTFT, and throughput versus latency. Prefill runs in parallel and decode runs one token at a time, which is why every current Claude model charges 5x more per output token than per input token.
- [Context rot](https://www.trychroma.com/research/context-rot) · Chroma · July 2025 · 30 minutes. Accuracy falls as input grows across 18 models, the basis for step 4.
- [Generation configurations](https://huyenchip.com/2024/01/16/sampling.html) · Chip Huyen · January 2024 · 13 minutes. Temperature, top-k, top-p, and why outputs vary.

**Stretch:** the rest of the Karpathy video (1:01 to 2:07 covers post-training and hallucinations), his [tokenizer build](https://www.youtube.com/watch?v=zduSFxRajkE), and [Stanford CS336](https://cs336.stanford.edu/).

**Version notes:** Claude models from 4.7 on use a tokenizer that produces approximately 30% more tokens for the same text, so token counts depend on the model. Haiku 5.5 prices prompts over 100K tokens at 5x.

**Dropped from the original list:** *Mathematics for Machine Learning* (math not needed at this depth) and Chip Huyen chapters 1 and 2 (paid, and the free sources cover them).

## Outro

The model card is your first decision made from measurements, and the same format returns in M8, M11, and M14. Record the default model's cost per request in `notes/costs.md`, because M11 cuts cost per successful task in half from where it stands. M2 builds on the default model and uses the local model for fast iteration.
