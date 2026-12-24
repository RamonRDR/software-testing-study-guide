import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.testing_smoke import EXPECTED_TESTS, PROJECT, check


class TestingSmokeTests(unittest.TestCase):
    def copy(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        project = Path(folder.name) / "stockroom"
        shutil.copytree(PROJECT, project, ignore=shutil.ignore_patterns("__pycache__"))
        return project

    def test_tracked_suite_passes(self):
        self.assertEqual(check()[0], [])

    def test_wrong_count_is_an_error(self):
        errors, _ = check(expected=1)
        self.assertTrue(any("expected 1 tests" in e for e in errors), errors)

    def test_defect_in_the_rules_is_an_error(self):
        project = self.copy()
        rules = project / "stockroom" / "rules.py"
        text = rules.read_text(encoding="utf-8")
        broken = text.replace("product.quantity <= product.reorder_point",
                              "product.quantity < product.reorder_point")
        self.assertNotEqual(text, broken)
        rules.write_text(broken, encoding="utf-8")
        errors, _ = check(project)
        self.assertTrue(any("exit code 1" in e for e in errors), errors)

    def test_order_dependence_is_an_error(self):
        project = self.copy()
        for path in (project / "tests").glob("test_*.py"):
            path.unlink()
        (project / "tests" / "test_rules.py").write_text(
            "import stockroom.rules\n\nSEEN = []\n\n"
            "def test_first():\n    SEEN.append(1)\n\n"
            "def test_second():\n    assert SEEN\n", encoding="utf-8")
        errors, _ = check(project, expected=2)
        self.assertTrue(any(e.startswith("reverse order: exit code 1") for e in errors), errors)

    def test_skipped_test_is_an_error(self):
        project = self.copy()
        with (project / "tests" / "test_rules.py").open("a", encoding="utf-8") as file:
            file.write("\n\n@pytest.mark.skip(reason='example')\ndef test_skipped():\n    pass\n")
        errors, _ = check(project, expected=EXPECTED_TESTS + 1)
        self.assertTrue(any("test_skipped skipped" in e for e in errors), errors)


if __name__ == "__main__":
    unittest.main()
