# practice/m06/bisecting-history/example/make_history.py
"""Create a small Git repository with a defect somewhere in its history.

    python practice/m06/bisecting-history/example/make_history.py FOLDER

FOLDER must not exist yet and must be outside any other repository. Nothing
else on the computer changes, and the network is not used.
"""
import os
import subprocess
import sys
from pathlib import Path

DELIVERY = '''from datetime import timedelta


def delivery_day(today):
    """Two days after the order. A weekend moves it to Monday."""
    day = today + timedelta(days=2)
    while day.weekday() >= 5:
        day += timedelta(days=1)
    return day
'''
COST = '''

def delivery_cost(units):
    """Orders of 10 units or more have free delivery."""
    if units >= 10:
        return 0
    return 5
'''
CHECK = '''from datetime import date

from delivery import delivery_day


def test_order_on_thursday_arrives_on_monday():
    assert delivery_day(date(2027, 1, 14)) == date(2027, 1, 18)
'''
# Subject, file, old text and new text. Without old text, the new one goes at the end.
COMMITS = [
    ("Add the delivery day", "delivery.py", "", DELIVERY),
    ("Add a README", "README.md", "", "# Deliveries\n"),
    ("Explain the delivery day", "README.md", "", "\nOrders arrive in two days.\n"),
    ("Add the delivery cost", "delivery.py", "", COST),
    ("Explain the delivery cost", "README.md", "", "\nLarge orders have free delivery.\n"),
    ("Describe the module", "delivery.py", "from datetime",
     '"""Rules for deliveries."""\nfrom datetime'),
    ("Simplify the weekend rule", "delivery.py",
     "    while day.weekday() >= 5:", "    if day.weekday() > 5:"),
    ("Mention the weekend", "README.md", "", "\nThere are no deliveries on weekends.\n"),
    ("Name the cost", "delivery.py", "    return 5", "    cost = 5\n    return cost"),
    ("Shorten the cost rule", "delivery.py",
     "    if units >= 10:\n        return 0\n    cost = 5\n    return cost",
     "    return 0 if units > 10 else 5"),
    ("Add the opening hours", "README.md", "", "\nOpen from 9 to 17.\n"),
    ("Correct the opening hours", "README.md", "9 to 17", "8 to 17"),
]


def git(folder, *arguments, day=1):
    """Run git in this folder only, with the same author and dates every time."""
    environment = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    moment = f"2027-01-{day:02}T09:00:00+0000"
    environment.update(GIT_AUTHOR_DATE=moment, GIT_COMMITTER_DATE=moment)
    return subprocess.run(["git", *arguments], cwd=folder, env=environment,
                          capture_output=True, text=True, encoding="utf-8")


def make_history(folder):
    if folder.exists():
        raise SystemExit(f"{folder.name} already exists. Choose a new name.")
    if not folder.parent.is_dir():
        raise SystemExit("The folder above the new one does not exist.")
    if git(folder.parent, "rev-parse", "--git-dir").returncode == 0:
        raise SystemExit("This place is inside a repository. Choose another one.")
    folder.mkdir()
    git(folder, "init", "--initial-branch=main").check_returncode()
    for name, value in (("user.name", "Example Author"), ("user.email", "author@example.com"),
                        ("commit.gpgsign", "false"), ("core.autocrlf", "false")):
        git(folder, "config", "--local", name, value).check_returncode()
    for day, (subject, name, old, new) in enumerate(COMMITS, start=1):
        path = folder / name
        text = path.read_text(encoding="utf-8") if path.exists() else ""
        text = text.replace(old, new, 1) if old else text + new
        path.write_text(text, encoding="utf-8", newline="\n")
        git(folder, "add", name).check_returncode()
        git(folder, "commit", "--no-verify", "-m", subject, day=day).check_returncode()
    # This file is not in any commit, so it stays when Git changes the others.
    (folder / "test_thursday.py").write_text(CHECK, encoding="utf-8", newline="\n")
    print(f"{len(COMMITS)} commits created in {folder.name}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Give the name of the new folder.")
    make_history(Path(sys.argv[1]).resolve())
