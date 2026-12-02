#!/usr/bin/env bash
# Sets up this repo on a Mac. Each step says what it does and skips work that is already done.
set -euo pipefail
cd "$(dirname "$0")/.."

step() { printf '\n==> %s\n' "$1"; }

step "Homebrew"
command -v brew >/dev/null || { echo "Install Homebrew first: https://brew.sh"; exit 1; }
echo "found $(brew --version | head -1)"

step "uv and Python 3.12"
command -v uv >/dev/null || brew install uv
uv python install 3.12

step "τ-bench, pinned release in vendor/"
make --no-print-directory vendor
echo "vendor/tau2-bench at $(git -C vendor/tau2-bench describe --tags)"

step "Python dependencies"
uv sync

step ".env"
if [ ! -f .env ]; then cp .env.example .env; echo "created .env from .env.example. Fill in the keys, then run make setup again."; fi
set -a; source .env; set +a
missing=""
for key in ANTHROPIC_API_KEY LANGFUSE_PUBLIC_KEY LANGFUSE_SECRET_KEY LANGFUSE_BASE_URL CHAT_PASSWORD; do
  [ -n "${!key:-}" ] || missing="$missing$key "
done
[ -z "$missing" ] && echo "all keys set" || echo "still empty: $missing"

step "gitleaks and git hooks"
command -v gitleaks >/dev/null || brew install gitleaks
echo "found gitleaks $(gitleaks version)"
if [ -f .pre-commit-config.yaml ]; then uv run pre-commit install; else echo "no .pre-commit-config.yaml yet, M0 step 8 adds it"; fi

step "Smoke tests"
uv run python -c "from tau2.runner import get_tasks; n = len(get_tasks('airline', task_split_name='train')); assert n == 30, n; print('τ-bench airline train split: 30 tasks')"
[ -z "$missing" ] || { echo; echo "Setup finished, but .env still has empty keys: $missing"; exit 1; }
echo; echo "Setup complete."
