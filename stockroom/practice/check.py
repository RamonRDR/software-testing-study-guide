"""Check a test suite against planted defects (ADR-0006).

Run it from the stockroom folder, with the environment of M00 active:

    python practice/check.py m00/first-test             your suite, in start
    python practice/check.py m00/first-test --solution  the published solution
    python practice/check.py tests                      the project's own suite

The suite must pass on the correct code and fail on each planted defect. The
defects are planted in a temporary copy, so your files never change.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ElementTree
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
RULES = "stockroom/rules.py"
TIMEOUT = 60


class CheckError(Exception):
    """The check cannot give a result, and the message says why."""


def load_catalog(project=PROJECT):
    return json.loads((project / "practice" / "defects.json").read_text(encoding="utf-8"))


def plant(source, defect):
    """Return the source with the defect, which must fit in exactly one place."""
    if source.count(defect["old"]) != 1:
        raise CheckError("the defect does not match " + RULES
                         + ". Restore that file and try again.")
    return source.replace(defect["old"], defect["new"])


def run_suite(project, suite, defect=None, options=("-q",)):
    """Run the suite in a temporary copy. Return the process and its outcomes."""
    environment = {k: v for k, v in os.environ.items() if not k.startswith("PYTEST_")}
    environment.update(PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1",
                       PYTEST_DISABLE_PLUGIN_AUTOLOAD="1")
    with tempfile.TemporaryDirectory() as folder:
        copy = Path(folder) / "copy"
        ignore = shutil.ignore_patterns("__pycache__", ".pytest_cache")
        shutil.copytree(project / "stockroom", copy / "stockroom", ignore=ignore)
        shutil.copytree(suite, copy / "suite", ignore=ignore)
        shutil.copy(project / "pyproject.toml", copy)
        if defect:
            rules = copy / RULES
            rules.write_text(plant(rules.read_text(encoding="utf-8"), defect), encoding="utf-8")
        report = Path(folder) / "report.xml"
        try:
            process = subprocess.run(
                [sys.executable, "-m", "pytest", "-p", "no:cacheprovider", *options,
                 f"--junitxml={report}", "-o", "junit_logging=no", "suite"],
                cwd=copy, env=environment, capture_output=True, text=True,
                encoding="utf-8", errors="replace", timeout=TIMEOUT)
        except subprocess.TimeoutExpired:
            raise CheckError(f"the suite did not finish in {TIMEOUT} seconds") from None
        outcomes = []
        if report.exists():
            for case in ElementTree.parse(report).getroot().iter("testcase"):
                kinds = {child.tag for child in case}
                outcomes.append("skipped" if "skipped" in kinds else
                                "failed" if "failure" in kinds else
                                "error" if "error" in kinds else "passed")
        return process, outcomes


def baseline(project, suite):
    """Require a suite that passes on the correct code. Return its test count."""
    process, outcomes = run_suite(project, suite)
    if process.returncode == 5:
        raise CheckError("pytest found no tests in this folder")
    if process.returncode != 0:
        raise CheckError("the suite must pass on the correct code first\n\n"
                         + process.stdout + process.stderr)
    if "skipped" in outcomes:
        raise CheckError("skipped or expected-to-fail tests are not accepted here")
    return len(outcomes)


def check(suite, names, project=PROJECT, catalog=None):
    """Return the number of tests and, for each defect, whether it was caught."""
    defects = (catalog or load_catalog(project))["defects"]
    count = baseline(project, suite)
    caught = {}
    for name in names:
        process, outcomes = run_suite(project, suite, defects[name])
        # Only a test that ran and failed counts, not a suite that broke.
        if process.returncode not in (0, 1) or len(outcomes) != count:
            raise CheckError(f"the suite could not run with {name}\n\n"
                             + process.stdout + process.stderr)
        if "error" in outcomes and "failed" not in outcomes:
            raise CheckError(f"only a fixture failed with {name}. A test must fail\n\n"
                             + process.stdout + process.stderr)
        caught[name] = "failed" in outcomes
    return count, caught


def main(arguments=None):
    catalog = load_catalog()
    parser = argparse.ArgumentParser(description="Check a test suite against planted defects.")
    parser.add_argument("exercise", choices=[*catalog["exercises"], "tests"])
    parser.add_argument("--solution", action="store_true",
                        help="check the published solution instead of start")
    parser.add_argument("--show", metavar="DEFECT", choices=list(catalog["defects"]),
                        help="show the pytest output with one planted defect")
    options = parser.parse_args(arguments)
    if options.exercise == "tests":
        suite, names = PROJECT / "tests", list(catalog["defects"])
    else:
        folder = "solution" if options.solution else "start"
        suite = PROJECT / "practice" / options.exercise / folder
        names = catalog["exercises"][options.exercise]
    try:
        if options.show:
            process, _ = run_suite(PROJECT, suite, catalog["defects"][options.show],
                                   ("-q", "--tb=short"))
            print(process.stdout + process.stderr, end="")
            return process.returncode
        count, caught = check(suite, names, catalog=catalog)
    except CheckError as error:
        print(f"Not checked: {error}")
        return 1
    print(f"Tests that pass on the correct code: {count}")
    for name, found in caught.items():
        print(f"{'caught' if found else 'MISSED'}  {name}: {catalog['defects'][name]['description']}")
    print(f"Planted defects caught: {sum(caught.values())} of {len(caught)}")
    if all(caught.values()):
        print("This does not prove that the suite is complete.")
        return 0
    return 1


if __name__ == "__main__":
    # A redirected Windows output may not accept every character of a test.
    sys.stdout.reconfigure(errors="replace")
    raise SystemExit(main())
