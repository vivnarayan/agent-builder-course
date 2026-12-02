# M14 Post-training and distillation

Week 17 · 10 hours · starts from `m13-done`

You fine-tune a small open model for the triage step on your Mac and replace the hosted classifier if the small model wins.

## Goals

By the end you can:

- Generate 3,000 labeled triage examples with a frontier model, filter them with your judge, and hold out 300 you check by hand.
- Fine-tune a 1B to 4B open model, quantized to 4 bits, with LoRA (low-rank adaptation) using MLX on a 16 GB Mac. One report puts LoRA on a 4B 4-bit model at 5 to 6 GB of memory. Nobody has published a measured M3 figure, so step 2 records yours.
- Compare the fine-tuned model with the prompted classifier on accuracy, p50 latency, cost per 1K requests, and calibration.
- Make the go or no-go call and apply it.

## What changes in the agent

The triage step runs on the fine-tuned model if it wins, served locally in development and from Fly in production. If it loses, the agent stays as it is and the memo says why.

## Steps

1. **Data.** Generate, filter, and hold out.
2. **Train.** LoRA fine-tuning with mlx-lm.
3. **Compare.** On the held-out 300 and on the M2 labeled set.
4. **Decide and apply.**
5. **Optional:** preference tuning or reinforcement learning with a verifiable reward (correct intent plus valid JSON). mlx-lm itself has no DPO or GRPO trainer, so this step uses the community mlx-lm-lora package on a model of 0.5B to 1.7B parameters.

## Done when

`make check m=14` passes:

- `notes/m14-model-card.md` covers the fine-tuned model.
- The decision is applied, and train pass^1 stays within noise of M13.

**Test out:** if you have fine-tuned and evaluated an open model on your own task, do steps 3 and 4 with a model you train in an afternoon.

## Sources

**Core:** [Fine-tuning with LoRA or QLoRA in mlx-lm](https://github.com/ml-explore/mlx-lm/blob/main/mlx_lm/LORA.md) · Apple MLX team · September 2026 · 15 minutes. The tool you train with: LoRA, QLoRA, prompt masking, fusing, and memory settings for small machines.

**Optional:**

- [Explore large language models on Apple silicon with MLX](https://developer.apple.com/videos/play/wwdc2025/298/) · Apple, WWDC25 · 20 minutes (fine-tuning starts at 11:39). LoRA on a 4-bit model end to end.
- [LoRA without regret](https://thinkingmachines.ai/blog/lora/) · John Schulman et al., Thinking Machines · September 2025 · 25 minutes. Learning rate approximately 10x full fine-tuning, LoRA on every layer, and how batch size affects LoRA.
- [RLHF book](https://rlhfbook.com/) · Nathan Lambert · 2026 · 45 minutes for the direct-alignment and verifiable-rewards chapters.

**Reference:** [LoRA](https://arxiv.org/abs/2106.09685), [QLoRA](https://arxiv.org/abs/2305.14314), [DPO](https://arxiv.org/abs/2305.18290), the GRPO section of [DeepSeekMath](https://arxiv.org/abs/2402.03300), [mlx-lm-lora](https://github.com/Goekdeniz-Guelmez/mlx-lm-lora) for step 5, and the Hugging Face LLM course [chapter 11](https://huggingface.co/learn/llm-course/chapter11/1) (assumes an NVIDIA GPU).

**Dropped from the original list:** the smol course (cohort-paced and GPU-first), Unsloth (no confirmed training on Apple silicon), and Chip Huyen chapters 7 and 8 (paid).

## Outro

Every component of the agent has now been chosen with measurements. M15 runs the 20 test tasks you have held out since M2, for the first and only time, and publishes the results.
