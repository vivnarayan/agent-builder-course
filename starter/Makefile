.PHONY: setup vendor check serve bench

TAU2_TAG := v2.0.0
-include .env
AGENT_LLM ?= anthropic/claude-sonnet-5-5
SIM_LLM ?= anthropic/claude-haiku-5-5

# Install everything and run the smoke tests. Safe to run again.
setup:
	./scripts/setup.sh

# Clone τ-bench at the pinned release. CI uses this target too.
vendor:
	@test -d vendor/tau2-bench || git clone --quiet --depth 1 --branch $(TAU2_TAG) -c advice.detachedHead=false https://github.com/sierra-research/tau2-bench vendor/tau2-bench

# `make check m=0` runs one module's checks. `make check` runs every module up to your latest mNN-done tag.
check:
	uv run course-check $(m)

# Run the chat service at http://127.0.0.1:8000 with live reload.
serve:
	uv run uvicorn app.main:app --reload --port 8000

# Run airline train tasks: `make bench name=m00-task-11 ids=11`, or `make bench name=train-1 n=30`.
# Results land in vendor/tau2-bench/data/simulations/<name>.
# The empty args matter: τ-bench sends temperature 0 by default, and Claude 5.x models reject temperature.
TASKS = $(if $(ids),--task-ids $(ids),--num-tasks $(n))
bench:
	uv run tau2 run --domain airline --task-split-name train $(TASKS) \
		--agent llm_agent --agent-llm $(AGENT_LLM) --agent-llm-args '{}' \
		--user-llm $(SIM_LLM) --user-llm-args '{}' \
		--communicate-judge '{"model": "$(SIM_LLM)", "model_args": {}}' \
		--save-to $(name)
