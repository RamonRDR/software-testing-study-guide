"""Fixed smoke of the Stockroom suite (ADR-0003, ADR-0004, ADR-0005).

Requires the hashed lock in requirements/runtime.txt. Runs only the suite
tracked in this repository, twice: in file order and in reverse order. Both
runs must pass with the same tests, without skips, and the rules must have
full branch coverage. Learner code is never executed.
"""
import json
import os
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ElementTree
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "stockroom"
TIMEOUT = 120
# Update on purpose, together with the suite.
EXPECTED_TESTS = 28
ENVIRONMENT = {"PYTHONDONTWRITEBYTECODE": "1", "PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1"}


def pytest_run(project, *arguments):
    environment = {k: v for k, v in os.environ.items()
                   if not k.startswith(("PYTEST_", "COV_", "COVERAGE_"))}
    environment.update(ENVIRONMENT)
    return subprocess.run(
        [sys.executable, "-m", "pytest", "-p", "no:cacheprovider", *arguments],
        cwd=project, env=environment, capture_output=True, text=True,
        encoding="utf-8", timeout=TIMEOUT)


def collect(project):
    """Return the node IDs in the order pytest runs them."""
    result = pytest_run(project, "--collect-only", "-q")
    if result.returncode != 0:
        raise RuntimeError("collection failed:\n" + result.stdout + result.stderr)
    return [line for line in result.stdout.splitlines() if "::" in line]


def outcomes(report):
    """Return (name, outcome) for each test of a JUnit report, in run order."""
    found = []
    for case in ElementTree.parse(report).getroot().iter("testcase"):
        kinds = [child.tag for child in case if child.tag in ("failure", "error", "skipped")]
        found.append((case.get("name"), kinds[0] if kinds else "passed"))
    return found


def check(project=PROJECT, expected=EXPECTED_TESTS):
    errors = []
    nodes = collect(project)
    if len(nodes) != expected:
        errors.append(f"expected {expected} tests, collected {len(nodes)}")
    runs = []
    with tempfile.TemporaryDirectory() as folder:
        for label, order in (("file order", nodes), ("reverse order", nodes[::-1])):
            report = Path(folder) / "report.xml"
            data = Path(folder) / "coverage.json"
            result = pytest_run(
                project, "-q", "-p", "pytest_cov", "--cov=stockroom", "--cov-branch",
                f"--cov-report=json:{data}", f"--junitxml={report}", *order)
            if result.returncode != 0:
                errors.append(f"{label}: exit code {result.returncode}\n{result.stdout}{result.stderr}")
                continue
            results = outcomes(report)
            runs.append([name for name, _ in results])
            errors.extend(f"{label}: {name} {outcome}" for name, outcome in results if outcome != "passed")
            covered = json.loads(data.read_text(encoding="utf-8"))["totals"]
            if covered["missing_lines"] or covered.get("missing_branches"):
                errors.append(f"{label}: incomplete coverage of the rules")
    if len(runs) == 2 and runs[1] != runs[0][::-1]:
        errors.append("the second run did not use the reverse order")
    return errors, len(nodes)


if __name__ == "__main__":
    problems, count = check()
    for problem in problems:
        print(problem, file=sys.stderr)
    print(f"Stockroom: {count} tests in two orders; {len(problems)} errors.")
    raise SystemExit(bool(problems))
