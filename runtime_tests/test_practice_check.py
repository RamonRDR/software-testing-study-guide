"""The planted-defect checker accepts good suites and rejects weak ones."""
import contextlib
import importlib.util
import io
import os
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "stockroom"
SPEC = importlib.util.spec_from_file_location("practice_check", PROJECT / "practice" / "check.py")
checker = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(checker)
CATALOG = checker.load_catalog()
IMPORTS = "import pytest\nfrom stockroom.rules import Product, remove\n\n"
GOOD = IMPORTS + (
    "def test_remove():\n"
    "    assert remove(Product('CAB-001', 'USB cable', 10, 4), 3).quantity == 7\n")


def run(*arguments):
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        code = checker.main(list(arguments))
    return code, output.getvalue()


def run_exercises(*options):
    """Run the checker once per exercise, as a learner does, a few at a time."""
    def one(exercise):
        process = subprocess.run(
            [sys.executable, "practice/check.py", exercise, *options], cwd=PROJECT,
            env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONUTF8": "1"},
            capture_output=True, text=True, encoding="utf-8")
        return process.returncode, process.stdout + process.stderr
    with ThreadPoolExecutor(checker.WORKERS) as pool:
        return dict(zip(CATALOG["exercises"], pool.map(one, CATALOG["exercises"])))


class PracticeCheckTests(unittest.TestCase):
    def suite(self, text):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        (Path(folder.name) / "test_it.py").write_text(text, encoding="utf-8")
        return Path(folder.name)

    def assert_not_checked(self, text, message):
        with self.assertRaisesRegex(checker.CheckError, message):
            checker.check(self.suite(text), ["remove-adds-units"])

    def test_every_defect_fits_in_one_place(self):
        for name, defect in CATALOG["defects"].items():
            with self.subTest(defect=name):
                source = (PROJECT / checker.target(defect)).read_text(encoding="utf-8")
                broken = checker.plant(source, defect)
                self.assertNotEqual(broken, source)
                compile(broken, name, "exec")

    def test_solutions_catch_every_defect(self):
        for exercise, (code, output) in run_exercises("--solution").items():
            names = CATALOG["exercises"][exercise]["defects"]
            with self.subTest(exercise=exercise):
                self.assertEqual(code, 0, output)
                self.assertIn(f"caught: {len(names)} of {len(names)}", output)

    def test_starts_are_incomplete_as_documented(self):
        """Each exercise records what its start folder does before the learner changes it."""
        for exercise, (code, output) in run_exercises().items():
            with self.subTest(exercise=exercise):
                self.assertEqual(code, 1, output)
                self.assertIn(CATALOG["exercises"][exercise]["start"], output)

    def test_project_suite_catches_every_defect(self):
        """Try the tests of the changed file first, then the details, and only then the whole suite."""
        def caught_by_one_file(defect):
            for name in ("test_" + Path(checker.target(defect)).name, "test_details.py"):
                suite = PROJECT / "tests" / name
                if suite.exists():
                    process, outcomes = checker.run_suite(PROJECT, suite, defect)
                    if process.returncode == 1 and "failed" in outcomes:
                        return True
            return False

        defects = CATALOG["defects"]
        with ThreadPoolExecutor(checker.WORKERS) as pool:
            caught = dict(zip(defects, pool.map(caught_by_one_file, defects.values())))
        left = [name for name, found in caught.items() if not found]
        self.assertLess(len(left), len(defects))
        _, found = checker.check(PROJECT / "tests", left)
        self.assertEqual([name for name in left if not found[name]], [])

    def test_one_file_of_the_project_suite(self):
        code, output = run("tests/test_orders.py")
        self.assertEqual(code, 0, output)
        self.assertIn("decision-ignores-payment", output)
        self.assertNotIn("remove-adds-units", output)

    def test_order_dependence_is_reported(self):
        text = "SEEN = []\n\n\ndef test_a():\n    SEEN.append(1)\n\n\ndef test_b():\n    assert SEEN\n"
        self.assertEqual(checker.check(self.suite(text), []), (2, {}))
        with self.assertRaisesRegex(checker.CheckError, "in reverse order"):
            checker.check(self.suite(text), [], any_order=True)
        self.assertEqual(checker.check(self.suite(GOOD), [], any_order=True), (1, {}))

    def test_skip_in_the_reverse_order_is_reported(self):
        text = ("import pytest\n\nSEEN = []\n\n\ndef test_a():\n    SEEN.append(1)\n\n\n"
                "def test_b():\n    if not SEEN:\n        pytest.skip('run test_a first')\n")
        self.assertEqual(checker.check(self.suite(text), []), (2, {}))
        with self.assertRaisesRegex(checker.CheckError, "in reverse order"):
            checker.check(self.suite(text), [], any_order=True)

    def test_set_order_dependence_is_reported(self):
        text = ("def test_set():\n"
                "    assert ', '.join({'CAB-001', 'MOU-001'}) == 'CAB-001, MOU-001'\n")
        with self.assertRaisesRegex(checker.CheckError, "passes in some runs"):
            checker.require_same_result(PROJECT, self.suite(text), 1, range(1, 6))
        checker.require_same_result(PROJECT, self.suite(GOOD), 1, [1, 2])

    def test_code_of_the_learner_is_checked(self):
        """The acceptance tests and the learner's suite run on the learner's code."""
        source = (PROJECT / checker.RULES).read_text(encoding="utf-8")
        wrong = checker.plant(source, CATALOG["defects"]["remove-adds-units"])
        own, acceptance = self.suite(GOOD), self.suite(GOOD)
        (own / "code").mkdir()
        rules = own / "code" / "rules.py"
        rules.write_text(source, encoding="utf-8")
        self.assertEqual(checker.check_code(PROJECT, own, acceptance), 1)
        rules.write_text(wrong, encoding="utf-8")
        with self.assertRaisesRegex(checker.CheckError, "acceptance tests fail on your code"):
            checker.check_code(PROJECT, own, acceptance)
        # The planted defects always use the original code, not the learner's.
        self.assertEqual(checker.check(own, []), (1, {}))
        rules.write_text(source, encoding="utf-8")
        (own / "test_it.py").write_text(GOOD.replace("== 7", "== 8"), encoding="utf-8")
        with self.assertRaisesRegex(checker.CheckError, "your suite must also pass"):
            checker.check_code(PROJECT, own, acceptance)

    def test_run_only_shows_the_result(self):
        code, output = run("m00/first-test", "--solution", "--run")
        self.assertEqual(code, 0, output)
        self.assertIn("passed", output)
        self.assertNotIn("Planted defects", output)

    def test_repeated_names_are_refused(self):
        with tempfile.TemporaryDirectory() as folder:
            for name in ("m00", "m01"):
                path = Path(folder) / "practice" / name
                path.mkdir(parents=True)
                (path / "defects.json").write_text('{"exercises": {"same": {}}}', encoding="utf-8")
            (Path(folder) / "practice" / "defects.json").write_text("{}", encoding="utf-8")
            with self.assertRaisesRegex(checker.CheckError, "repeated name"):
                checker.load_catalog(Path(folder))

    def test_good_and_weak_suites(self):
        names = ["remove-adds-units", "remove-ignores-amount"]
        self.assertEqual(checker.check(self.suite(GOOD), names), (1, dict.fromkeys(names, True)))
        weak = self.suite(GOOD.replace(", 3)", ", 1)").replace("== 7", "== 9"))
        self.assertEqual(checker.check(weak, names), (1, dict(zip(names, (True, False)))))

    def test_accents_survive_in_the_output(self):
        text = GOOD.replace("test_remove", "test_retirar_não_soma")
        process, _ = checker.run_suite(PROJECT, self.suite(text),
                                       CATALOG["defects"]["remove-adds-units"])
        self.assertIn("test_retirar_não_soma", process.stdout)

    def test_suite_must_pass_on_the_correct_code(self):
        self.assert_not_checked(GOOD.replace("== 7", "== 8"), "must pass on the correct code")

    def test_broken_or_empty_suites_are_not_checked(self):
        self.assert_not_checked("import missing_module\n", "must pass on the correct code")
        self.assert_not_checked("", "found no tests")

    def test_skipped_and_expected_failures_are_not_accepted(self):
        skipped = GOOD + "\n\n@pytest.mark.skip(reason='x')\ndef test_skip():\n    pass\n"
        self.assert_not_checked(skipped, "not accepted")
        xfail = GOOD + "\n\n@pytest.mark.xfail(reason='x')\ndef test_xfail():\n    assert False\n"
        self.assert_not_checked(xfail, "not accepted")

    def test_suite_that_breaks_with_the_defect_is_not_a_catch(self):
        text = GOOD + "\nassert remove(Product('CAB-001', 'USB cable', 10, 4), 3).quantity == 7\n"
        self.assert_not_checked(text, "could not run with remove-adds-units")

    def test_fixture_error_is_not_a_catch(self):
        fixture = GOOD + (
            "\n\n@pytest.fixture\ndef empty():\n"
            "    return remove(Product('CAB-001', 'USB cable', 10, 4), 10)\n\n\n"
            "def test_nothing(empty):\n    pass\n")
        name = "remove-rejects-last-unit"
        with self.assertRaisesRegex(checker.CheckError, "only a fixture failed with " + name):
            checker.check(self.suite(fixture), [name])
        # A test that also fails is a catch, whatever happens to the fixture.
        real = fixture + (
            "\n\ndef test_empty_the_stock():\n"
            "    assert remove(Product('CAB-001', 'USB cable', 10, 4), 10).quantity == 0\n")
        self.assertEqual(checker.check(self.suite(real), [name]), (3, {name: True}))

    def test_changed_rules_are_reported(self):
        with self.assertRaisesRegex(checker.CheckError, "Restore that file"):
            checker.plant("nothing here", CATALOG["defects"]["restock-always"])

    def test_project_files_do_not_change(self):
        before = (PROJECT / checker.RULES).read_bytes()
        run("m00/first-test", "--solution")
        self.assertEqual((PROJECT / checker.RULES).read_bytes(), before)

    def test_show_prints_the_failure(self):
        code, output = run("tests", "--show", "restock-always")
        self.assertEqual(code, 1)
        self.assertIn("test_restock_at_or_below_the_reorder_point[5-False]", output)


if __name__ == "__main__":
    unittest.main()
