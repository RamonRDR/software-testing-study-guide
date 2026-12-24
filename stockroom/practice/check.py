"""Check a test suite against planted defects (ADR-0006).

Run it from the stockroom folder, with the environment of M00 active:

    python practice/check.py m00/first-test             your suite, in start
    python practice/check.py m00/first-test --solution  the published solution
    python practice/check.py m00/first-test --run       only run your suite, in full
    python practice/check.py tests                      the project's own suite
    python practice/check.py tests/test_rules.py        one file of that suite

The suite must pass on the correct code and fail on each planted defect. The
defects are planted in a temporary copy, so your files never change.

Some projects also ask you to change the code of Stockroom. Your version is in the
folder code, inside start, and fixed acceptance tests check it. --run uses it too.

The defects of Stockroom are in practice/defects.json. The exercises of each
module, and the defects that only they use, are in practice/mNN/defects.json.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ElementTree
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
RULES = "stockroom/rules.py"
TIMEOUT = 60
# Each defect has its own copy and its own process, so a few can run together.
WORKERS = 4


class CheckError(Exception):
    """The check cannot give a result, and the message says why."""


def load_catalog(project=PROJECT):
    """Join the shared defects with the file of each module. Names never repeat."""
    practice = project / "practice"
    catalog = {"defects": {}, "exercises": {}}
    for path in [practice / "defects.json", *sorted(practice.glob("m*/defects.json"))]:
        part = json.loads(path.read_text(encoding="utf-8"))
        for kind, items in part.items():
            repeated = catalog[kind].keys() & items.keys()
            if repeated:
                raise CheckError(f"repeated name in {path.name}: {', '.join(sorted(repeated))}")
            catalog[kind].update(items)
    return catalog


def target(defect):
    """Return the file that receives the defect."""
    return defect.get("file", RULES)


def plant(source, defect):
    """Return the source with the defect, which must fit in exactly one place."""
    if source.count(defect["old"]) != 1:
        raise CheckError("the defect does not match " + target(defect)
                         + ". Restore that file and try again.")
    return source.replace(defect["old"], defect["new"])


def run_suite(project, suite, defect=None, options=("-q",), nodes=("suite",), code=None,
              hash_seed=None):
    """Run a folder or file in a temporary copy. Return the process and its outcomes.

    code is a folder whose files replace the ones of the package in the copy.
    """
    environment = {k: v for k, v in os.environ.items() if not k.startswith("PYTEST_")}
    environment.update(PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1",
                       PYTEST_DISABLE_PLUGIN_AUTOLOAD="1")
    if hash_seed is not None:
        environment["PYTHONHASHSEED"] = str(hash_seed)
    with tempfile.TemporaryDirectory() as folder:
        copy = Path(folder) / "copy"
        ignore = shutil.ignore_patterns("__pycache__", ".pytest_cache")
        shutil.copytree(project / "stockroom", copy / "stockroom", ignore=ignore)
        if suite.is_file():
            (copy / "suite").mkdir()
            shutil.copy(suite, copy / "suite")
        else:
            shutil.copytree(suite, copy / "suite",
                            ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache", "code"))
        for path in sorted(code.glob("*.py")) if code else []:
            shutil.copy(path, copy / "stockroom")
        shutil.copy(project / "pyproject.toml", copy)
        if defect:
            source = copy / target(defect)
            source.write_text(plant(source.read_text(encoding="utf-8"), defect), encoding="utf-8")
        report = Path(folder) / "report.xml"
        try:
            process = subprocess.run(
                [sys.executable, "-m", "pytest", "-p", "no:cacheprovider", *options,
                 f"--junitxml={report}", "-o", "junit_logging=no", *nodes],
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


def require_any_order(project, suite, count):
    """Require that all the tests also pass from the last test to the first."""
    listing, _ = run_suite(project, suite, options=("--collect-only", "-q"))
    nodes = [line for line in listing.stdout.splitlines() if "::" in line]
    process, outcomes = run_suite(project, suite, nodes=nodes[::-1])
    if process.returncode != 0 or outcomes != ["passed"] * count:
        raise CheckError("some tests fail or are skipped in reverse order\n\n"
                         + process.stdout + process.stderr)


def require_same_result(project, suite, count, seeds):
    """Require that the suite passes for several orders of the sets of Python."""
    for seed in seeds:
        process, outcomes = run_suite(project, suite, hash_seed=seed)
        if process.returncode != 0 or outcomes != ["passed"] * count:
            raise CheckError("the suite passes in some runs and fails in others\n\n"
                             + process.stdout + process.stderr)


def check_code(project, suite, acceptance):
    """Require that the learner's code passes the fixed tests and the learner's suite."""
    code = suite / "code"
    process, outcomes = run_suite(project, acceptance, code=code)
    if process.returncode != 0:
        raise CheckError("the acceptance tests fail on your code\n\n"
                         + process.stdout + process.stderr)
    process, _ = run_suite(project, suite, code=code)
    if process.returncode != 0:
        raise CheckError("your suite must also pass on your code\n\n"
                         + process.stdout + process.stderr)
    return len(outcomes)


def check(suite, names, project=PROJECT, catalog=None, any_order=False):
    """Return the number of tests and, for each defect, whether it was caught."""
    defects = (catalog or load_catalog(project))["defects"]
    count = baseline(project, suite)
    if any_order:
        require_any_order(project, suite, count)
    caught = {}
    with ThreadPoolExecutor(WORKERS) as pool:
        runs = list(pool.map(lambda name: run_suite(project, suite, defects[name]), names))
    for name, (process, outcomes) in zip(names, runs):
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
    files = sorted("tests/" + path.name for path in (PROJECT / "tests").glob("test_*.py"))
    parser.add_argument("exercise", choices=[*catalog["exercises"], "tests", *files])
    parser.add_argument("--solution", action="store_true",
                        help="check the published solution instead of start")
    parser.add_argument("--show", metavar="DEFECT", choices=list(catalog["defects"]),
                        help="show the pytest output with one planted defect")
    parser.add_argument("--run", action="store_true",
                        help="only run the suite, with your version of the code if there is one")
    options = parser.parse_args(arguments)
    details = catalog["exercises"].get(options.exercise, {})
    if options.exercise == "tests":
        suite, names = PROJECT / "tests", list(catalog["defects"])
    elif options.exercise in files:
        suite = PROJECT / options.exercise
        tested = "stockroom/" + suite.name.removeprefix("test_")
        names = [name for name, defect in catalog["defects"].items() if target(defect) == tested]
    else:
        folder = "solution" if options.solution else "start"
        suite = PROJECT / "practice" / options.exercise / folder
        names = details["defects"]
    try:
        if options.run:
            code = suite / "code" if details.get("code") else None
            process, _ = run_suite(PROJECT, suite, code=code)
            print(process.stdout + process.stderr, end="")
            return process.returncode
        if options.show:
            process, _ = run_suite(PROJECT, suite, catalog["defects"][options.show],
                                   ("-q", "--tb=short"))
            print(process.stdout + process.stderr, end="")
            return process.returncode
        if details.get("code"):
            accepted = check_code(PROJECT, suite, suite.parent / "acceptance")
            print(f"Acceptance tests that pass on your code: {accepted}")
        count, caught = check(suite, names, catalog=catalog,
                              any_order=details.get("anyOrder", False))
        require_same_result(PROJECT, suite, count, details.get("hashSeeds", []))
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
