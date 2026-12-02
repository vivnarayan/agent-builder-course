"""Shared fixtures. Loaded as a pytest plugin by the course-check command."""

import os
from pathlib import Path

import pytest
from dotenv import dotenv_values


@pytest.fixture(scope="session")
def repo() -> Path:
    """The learner's agent repo: the directory course-check runs from."""
    return Path.cwd()


@pytest.fixture(scope="session")
def env(repo: Path) -> dict[str, str]:
    """Values from the repo's .env, with the process environment taking precedence."""
    values = {k: v for k, v in dotenv_values(repo / ".env").items() if v}
    values.update({k: v for k, v in os.environ.items() if v})
    return values
