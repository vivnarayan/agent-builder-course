"""M0 checks: setup, CI, the local chat service, tracing, the secret scanner, and the cost notes."""

import json
import re
import secrets
import shutil
import string
import subprocess
import sys
import time
import uuid
from pathlib import Path

import httpx
import pytest

TAU2_TAG = "v2.0.0"
REQUIRED_ENV = [
    "ANTHROPIC_API_KEY",
    "LANGFUSE_PUBLIC_KEY",
    "LANGFUSE_SECRET_KEY",
    "LANGFUSE_BASE_URL",
    "CHAT_PASSWORD",
]
TRACE_DEADLINE_SECONDS = 90


def _run(*cmd: str, cwd: Path | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)


# Setup


def test_env_has_every_key(env):
    missing = [k for k in REQUIRED_ENV if not env.get(k)]
    assert not missing, f".env is missing values for: {', '.join(missing)}"


def test_tau2_is_the_pinned_release(repo):
    vendor = repo / "vendor" / "tau2-bench"
    assert vendor.is_dir(), "vendor/tau2-bench is missing. Run `make setup`."
    tag = _run("git", "describe", "--tags", "--exact-match", cwd=vendor).stdout.strip()
    assert tag == TAU2_TAG, f"vendor/tau2-bench is at {tag or 'an untagged commit'}, expected {TAU2_TAG}."


def test_tau2_loads_the_airline_train_split():
    from tau2.runner import get_tasks

    assert len(get_tasks("airline", task_split_name="train")) == 30


def test_agents_md_exists(repo):
    text = (repo / "AGENTS.md").read_text() if (repo / "AGENTS.md").exists() else ""
    assert len(text.split()) >= 30, "AGENTS.md is missing or under 30 words."


# CI and guards


def test_ci_scans_for_secrets(repo):
    workflows = list((repo / ".github" / "workflows").glob("*.y*ml"))
    assert workflows, "No GitHub Actions workflow in .github/workflows."
    assert any("gitleaks" in w.read_text() for w in workflows), "No workflow runs gitleaks."


def test_ci_is_green_on_main(repo):
    if not shutil.which("gh"):
        pytest.fail("The GitHub CLI `gh` is needed for this check.")
    out = _run("gh", "run", "list", "--branch", "main", "--limit", "1", "--json", "conclusion,status,url", cwd=repo)
    assert out.returncode == 0, out.stderr
    runs = json.loads(out.stdout)
    assert runs, "No workflow runs on main yet. Push to main."
    assert runs[0]["conclusion"] == "success", f"Latest run on main is {runs[0]['status']}/{runs[0]['conclusion']}: {runs[0]['url']}"


def _fake_anthropic_key() -> str:
    # Built at run time so no key-shaped string sits in this file. Matches gitleaks' anthropic-api-key rule.
    alphabet = string.ascii_letters + string.digits
    return "sk-ant-api03-" + "".join(secrets.choice(alphabet) for _ in range(93)) + "AA"


def test_secret_scanner_blocks_a_planted_key(repo, tmp_path):
    hook = repo / ".git" / "hooks" / "pre-commit"
    assert hook.exists() and "pre-commit" in hook.read_text(), "The pre-commit hook is not installed. Run `uv run pre-commit install`."
    config = repo / ".pre-commit-config.yaml"
    assert config.exists() and "gitleaks" in config.read_text(), ".pre-commit-config.yaml has no gitleaks hook."

    # Plant the key in a throwaway repo that uses your config, so your own index is never touched.
    _run("git", "init", "-q", cwd=tmp_path)
    shutil.copy(config, tmp_path / ".pre-commit-config.yaml")
    (tmp_path / "settings.py").write_text(f'ANTHROPIC_API_KEY = "{_fake_anthropic_key()}"\n')
    _run("git", "add", "-A", cwd=tmp_path)
    result = _run(sys.executable, "-m", "pre_commit", "run", "gitleaks", cwd=tmp_path)
    assert result.returncode != 0, f"gitleaks let a planted key through:\n{result.stdout}{result.stderr}"


# The local chat service


def _chat(url: str, password: str | None, session_id: str) -> httpx.Response:
    auth = ("learner", password) if password is not None else None
    payload = {"message": "What is the checked bag allowance for a basic economy ticket?", "session_id": session_id}
    return httpx.post(f"{url.rstrip('/')}/chat", json=payload, auth=auth, timeout=120)


@pytest.fixture(scope="module")
def agent_url(env) -> str:
    url = env.get("AGENT_URL", "http://127.0.0.1:8000")
    try:
        httpx.get(url, timeout=5)
    except httpx.HTTPError:
        pytest.fail(f"Nothing is answering at {url}. Start the service with `make serve`.")
    return url


def test_chat_rejects_a_missing_password(agent_url):
    assert _chat(agent_url, None, f"m00-noauth-{uuid.uuid4()}").status_code == 401


def test_chat_rejects_a_wrong_password(agent_url):
    assert _chat(agent_url, "not-the-password", f"m00-badauth-{uuid.uuid4()}").status_code == 401


def test_chat_replies_and_the_call_is_traced(agent_url, env):
    session_id = f"m00-check-{uuid.uuid4()}"
    response = _chat(agent_url, env["CHAT_PASSWORD"], session_id)
    assert response.status_code == 200, response.text[:500]
    assert len(response.text.strip()) > 20, f"Reply is too short to be an answer: {response.text!r}"

    from langfuse import Langfuse

    langfuse = Langfuse(
        public_key=env["LANGFUSE_PUBLIC_KEY"],
        secret_key=env["LANGFUSE_SECRET_KEY"],
        base_url=env["LANGFUSE_BASE_URL"],
    )
    # New traces take 15 to 30 seconds to become queryable, so poll with a deadline.
    deadline = time.monotonic() + TRACE_DEADLINE_SECONDS
    observations = []
    while time.monotonic() < deadline:
        observations = langfuse.api.observations.get_many(session_id=session_id).data
        if any(o.type == "GENERATION" for o in observations):
            return
        time.sleep(5)
    pytest.fail(
        f"No generation reached Langfuse for session {session_id} within {TRACE_DEADLINE_SECONDS} seconds "
        f"({len(observations)} observations found). Check that the session ID is propagated to the trace."
    )


def test_public_url_answers_if_set(env):
    url = env.get("PUBLIC_URL")
    if not url:
        pytest.skip("PUBLIC_URL is not set. Tailscale Funnel is optional in M0.")
    response = _chat(url, env["CHAT_PASSWORD"], f"m00-public-{uuid.uuid4()}")
    assert response.status_code == 200, response.text[:500]


# Notes


def _dollar_field(text: str, name: str) -> float | None:
    match = re.search(rf"^{name}:\s*\$?([0-9]+(?:\.[0-9]+)?)\s*$", text, re.MULTILINE)
    return float(match.group(1)) if match else None


def test_costs_are_measured(repo):
    path = repo / "notes" / "costs.md"
    assert path.exists(), "notes/costs.md is missing."
    text = path.read_text()
    task = _dollar_field(text, "task_cost_usd")
    train = _dollar_field(text, "train_run_usd")
    assert task and task > 0, "notes/costs.md needs a line `task_cost_usd: <amount>` with the measured cost of one task."
    assert train and train >= task * 10, "notes/costs.md needs a line `train_run_usd: <amount>` with the 30-task estimate."


def test_failures_are_recorded(repo):
    path = repo / "notes" / "m00-failures.md"
    assert path.exists(), "notes/m00-failures.md is missing."
    items = [line for line in path.read_text().splitlines() if re.match(r"\s*(?:[-*]|\d+\.)\s+\S", line)]
    assert len(items) >= 5, f"notes/m00-failures.md lists {len(items)} wrong answers, the module asks for 5."
