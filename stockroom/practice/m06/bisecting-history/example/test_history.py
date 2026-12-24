# practice/m06/bisecting-history/example/test_history.py
import os
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).with_name("make_history.py")
CHECK = [sys.executable, "-B", "-m", "pytest", "-q", "test_thursday.py"]


def run(command, folder):
    environment = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    return subprocess.run([str(part) for part in command], cwd=folder, env=environment,
                          capture_output=True, text=True, encoding="utf-8")


def test_bisect_finds_the_commit_that_changed_the_weekend_rule(tmp_path):
    shop = tmp_path / "shop-history"
    assert run([sys.executable, SCRIPT, shop], tmp_path).returncode == 0
    run(["git", "bisect", "start", "HEAD", "HEAD~11"], shop)
    assert run(["git", "bisect", "run", *CHECK], shop).returncode == 0
    found = run(["git", "log", "-1", "--format=%s", "refs/bisect/bad"], shop)
    assert found.stdout.strip() == "Simplify the weekend rule"


def test_an_existing_folder_is_refused(tmp_path):
    result = run([sys.executable, SCRIPT, tmp_path], tmp_path)
    assert result.returncode == 1
    assert list(tmp_path.iterdir()) == []
