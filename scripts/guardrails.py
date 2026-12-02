#!/usr/bin/env python3
"""Deterministic checks an agent-authored PR must pass before a human reviews it.

Fails when the PR:
  - touches protected paths (CI config, the guardrail itself, dependency manifests)
  - changes more lines than MAX_CHANGED_LINES
  - deletes test files or reduces the number of test functions
  - adds skip / xfail markers

Run from the repo root on the PR head, with BASE_REF set to the target branch.
"""
import os
import re
import subprocess
import sys

BASE = os.environ.get("BASE_REF", "main")
MAX_CHANGED_LINES = int(os.environ.get("MAX_CHANGED_LINES", "300"))
PROTECTED = (".github/", "scripts/guardrails.py", "pyproject.toml", "requirements.txt")
SKIP_MARKERS = re.compile(r"pytest\.mark\.skip|pytest\.skip\(|unittest\.skip|xfail")


def git(*args: str, check: bool = True) -> str:
    return subprocess.run(["git", *args], capture_output=True, text=True, check=check).stdout


def count_tests(ref: str) -> int:
    out = git("grep", "-c", "def test_", ref, "--", "*.py", check=False)
    return sum(int(line.rsplit(":", 1)[1]) for line in out.splitlines() if line.strip())


def main() -> int:
    merge_base = git("merge-base", f"origin/{BASE}", "HEAD").strip()
    diff_range = f"{merge_base}...HEAD"
    problems: list[str] = []

    total = 0
    for line in git("diff", "--numstat", diff_range).splitlines():
        added, deleted, path = line.split("\t", 2)
        if added != "-":
            total += int(added) + int(deleted)
        if path.startswith(PROTECTED):
            problems.append(f"Protected path changed: {path}")
    if total > MAX_CHANGED_LINES:
        problems.append(f"Diff too large: {total} lines changed (limit {MAX_CHANGED_LINES})")

    for path in git("diff", "--diff-filter=D", "--name-only", diff_range).splitlines():
        if path.startswith("tests/") or "test_" in path:
            problems.append(f"Test file deleted: {path}")

    before, after = count_tests(merge_base), count_tests("HEAD")
    if after < before:
        problems.append(f"Test count dropped: {before} -> {after}")

    for line in git("diff", "-U0", diff_range, "--", "*.py").splitlines():
        if line.startswith("+") and not line.startswith("+++") and SKIP_MARKERS.search(line):
            problems.append(f"Skip/xfail marker added: {line[1:].strip()}")

    report = "\n".join(f"- {p}" for p in problems) or "- All guardrails passed"
    print(report)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as fh:
            fh.write(f"## Agent guardrails\n\n{report}\n")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
