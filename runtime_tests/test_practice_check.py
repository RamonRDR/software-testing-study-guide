"""The planted-defect checker accepts good suites and rejects weak ones."""
import contextlib
import importlib.util
import io
import tempfile
import unittest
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
# What the published start folder does before the learner changes it.
STARTS = {"m00/first-test": "found no tests", "m00/test-layout": "found no tests",
          "m00/watching-a-test-fail": "MISSED"}


def run(*arguments):
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        code = checker.main(list(arguments))
    return code, output.getvalue()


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
        source = (PROJECT / checker.RULES).read_text(encoding="utf-8")
        for name, defect in CATALOG["defects"].items():
            with self.subTest(defect=name):
                broken = checker.plant(source, defect)
                self.assertNotEqual(broken, source)
                compile(broken, name, "exec")

    def test_solutions_catch_every_defect(self):
        self.assertEqual(set(STARTS), set(CATALOG["exercises"]))
        for exercise, names in CATALOG["exercises"].items():
            with self.subTest(exercise=exercise):
                code, output = run(exercise, "--solution")
                self.assertEqual(code, 0, output)
                self.assertIn(f"caught: {len(names)} of {len(names)}", output)

    def test_starts_are_incomplete_as_documented(self):
        for exercise, message in STARTS.items():
            with self.subTest(exercise=exercise):
                code, output = run(exercise)
                self.assertEqual(code, 1, output)
                self.assertIn(message, output)

    def test_project_suite_catches_every_defect(self):
        code, output = run("tests")
        self.assertEqual(code, 0, output)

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
