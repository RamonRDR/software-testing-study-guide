"""Run the commands and the Python sessions shown in the published lessons."""
import doctest
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from scripts.lesson_code import answers_path, blocks, consoles
from scripts.projects import published_projects, solution_path
from scripts.reference import published_references
from scripts.validate_curriculum import MANIFEST, parse_json

ROOT = Path(__file__).resolve().parents[1]
TIME = re.compile(r"in \d+\.\d+s")
# pytest draws its rules one column shorter on Windows.
RULE = re.compile(r"([=_!-])\1{2,}")
# Newer 3.12 patch releases underline more expressions in a traceback.
CARETS = re.compile(r"^ *\^+ *\n", re.MULTILINE)


def normalized(output):
    """Ignore run time, rule width, underlined code and the Windows path separator."""
    output = output.replace("\r\n", "\n").replace("\\", "/")
    output = CARETS.sub("", output)
    return RULE.sub(r"\1\1\1", TIME.sub("in 0.00s", output)).strip("\n")


def documents():
    """Published lessons, answers, reference and projects. The code is the same in all languages."""
    manifest = parse_json((ROOT / MANIFEST).read_text(encoding="utf-8"))
    for module in manifest["modules"]:
        published = [e for e in module["entries"]
                     if e["type"] == "lesson" and e["status"] == "published"]
        yield from (e["localizedPaths"]["en"] for e in published)
        if published:
            yield answers_path(module["id"], "en")
    yield from (e["localizedPaths"]["en"] for e in published_references(manifest))
    for project in published_projects(manifest):
        yield from (project["localizedPaths"]["en"], solution_path(project, "en"))


class LessonTests(unittest.TestCase):
    def setUp(self):
        # With CI or BUILD_NUMBER set, pytest prints a longer summary than a
        # learner sees in a terminal.
        self.environment = {k: v for k, v in os.environ.items()
                            if k not in ("CI", "BUILD_NUMBER")
                            and not k.startswith(("PYTEST_", "COV_", "COVERAGE_"))}
        self.environment.update(COLUMNS="80", PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1")

    def run_consoles(self, path):
        """Run the commands of one document, in order, in its own copy of the project."""
        found = []
        with tempfile.TemporaryDirectory() as folder:
            project = Path(folder) / "stockroom"
            shutil.copytree(ROOT / "stockroom", project,
                            ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
            # pytest cleans old folders in this place: sharing it would mix the documents.
            root = Path(folder) / "temp"
            root.mkdir()
            environment = {**self.environment, "PYTEST_DEBUG_TEMPROOT": str(root)}
            for command, output in consoles((ROOT / path).read_text(encoding="utf-8")):
                result = subprocess.run(
                    [sys.executable, *shlex.split(command)[1:]], cwd=project,
                    env=environment, capture_output=True, text=True,
                    encoding="utf-8", timeout=120)
                found.append((path, command, output, result.stdout + result.stderr))
        return found

    def test_consoles_show_the_real_output(self):
        with ThreadPoolExecutor(4) as pool:
            found = [run for runs in pool.map(self.run_consoles, documents()) for run in runs]
        self.assertGreater(len(found), 0)
        for path, command, output, real in found:
            with self.subTest(path=path, command=command):
                self.assertEqual(normalized(real), normalized(output))

    def test_python_sessions_show_the_real_output(self):
        total = 0
        sys.path.insert(0, str(ROOT / "stockroom"))
        self.addCleanup(sys.path.remove, str(ROOT / "stockroom"))
        for path in documents():
            code = "\n".join(code for language, code in blocks((ROOT / path).read_text(encoding="utf-8"))
                             if language == "pycon")
            if code:
                total += 1
                test = doctest.DocTestParser().get_doctest(code, {}, path, path, 0)
                report = []
                results = doctest.DocTestRunner(verbose=False).run(test, out=report.append)
                with self.subTest(path=path):
                    self.assertGreater(results.attempted, 0)
                    self.assertEqual(results.failed, 0, "".join(report))
        self.assertGreater(total, 0)


if __name__ == "__main__":
    unittest.main()
