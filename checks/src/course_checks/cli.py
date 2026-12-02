"""`course-check N` runs module N's checks against the repo in the current directory.

`course-check` with no number runs every module up to your latest `mNN-done` tag, so a
later change that breaks an earlier module shows up.
"""

import re
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).parent


def _latest_done() -> int:
    tags = subprocess.run(["git", "tag", "--list", "m*-done"], capture_output=True, text=True).stdout.split()
    done = [int(m.group(1)) for t in tags if (m := re.fullmatch(r"m(\d{2})-done", t))]
    return max(done, default=0)


def main() -> None:
    available = sorted(int(p.name[1:]) for p in HERE.glob("m[0-9][0-9]") if p.is_dir())
    arg = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].strip() else None
    if arg is not None:
        wanted = [int(arg)]
    else:
        wanted = [n for n in available if n <= _latest_done()]
    missing = [n for n in wanted if n not in available]
    if missing:
        sys.exit(f"No checks for module {missing[0]} in this course-checks version. Bump the course tag in pyproject.toml.")
    paths = [str(HERE / f"m{n:02d}") for n in wanted]
    sys.exit(pytest.main([*paths, "-v", "-p", "course_checks.fixtures", "-p", "no:cacheprovider", "--rootdir", str(Path.cwd())]))
