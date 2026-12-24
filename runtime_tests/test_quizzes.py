"""Run the code of the quizzes and compare it with the answers."""
import json
import os
import subprocess
import sys
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QUIZZES = ROOT / "assessments/quizzes.json"


def run(quiz):
    """Run the check of one quiz in the stockroom folder."""
    environment = {k: v for k, v in os.environ.items() if not k.startswith("PYTEST_")}
    environment.update(PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONPATH=".")
    result = subprocess.run([sys.executable, "-c", quiz["check"]["code"]], cwd=ROOT / "stockroom",
                            env=environment, capture_output=True, text=True, encoding="utf-8",
                            timeout=60)
    return result.stdout + result.stderr


class QuizCodeTests(unittest.TestCase):
    def test_code_gives_the_documented_output(self):
        quizzes = json.loads(QUIZZES.read_text(encoding="utf-8"))["quizzes"]
        checked = [quiz for quiz in quizzes if "check" in quiz]
        self.assertGreater(len(checked), 0)
        with ThreadPoolExecutor(4) as pool:
            outputs = list(pool.map(run, checked))
        for quiz, output in zip(checked, outputs):
            with self.subTest(quiz=quiz["id"]):
                self.assertEqual(output.strip(), quiz["check"]["output"].strip())
                if quiz["type"] == "text":
                    self.assertEqual(output.strip(), quiz["answer"])

    def test_pytest_reads_only_the_folder_of_the_quiz(self):
        """Without --confcutdir, pytest on Windows also reads the folders beside it.

        The run then fails when another program deletes one of them at that moment.
        """
        for quiz in json.loads(QUIZZES.read_text(encoding="utf-8"))["quizzes"]:
            code = quiz.get("check", {}).get("code", "")
            with self.subTest(quiz=quiz["id"]):
                self.assertEqual('"--rootdir"' in code, '"--confcutdir"' in code)


if __name__ == "__main__":
    unittest.main()
