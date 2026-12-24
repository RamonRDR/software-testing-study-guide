import ast
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

from scripts.validate import (SECRET, PRIVATE_DRIVE, required_groups, safe_target,
                              validate, confined_regular, tracked_regular_files,
                              requirement_errors)

ROOT = Path(__file__).resolve().parents[1]
HASH_A = "    --hash=sha256:" + "a" * 64
HASH_B = "    --hash=sha256:" + "b" * 64

class BootstrapTests(unittest.TestCase):
    def test_repository(self):
        errors, count = validate()
        self.assertEqual(errors, [])
        self.assertGreater(count, 0)

    def test_unique_locale_paths(self):
        groups = list(required_groups())
        paths = [p for group in groups for p in group]
        self.assertEqual(len(paths), len(set(paths)))
        self.assertTrue(all(len(group) == 3 for group in groups))

    def test_links_confined(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            root = base / "repo"
            root.mkdir()
            source = root / "README.md"
            source.write_text("# Hello", encoding="utf-8")
            (base / "outside.md").write_text("outside", encoding="utf-8")
            self.assertTrue(safe_target(root, source, "README.md"))
            self.assertFalse(safe_target(root, source, "../outside.md"))
            self.assertFalse(safe_target(root, source, "%2e%2e/outside.md"))
            self.assertFalse(safe_target(root, source, "missing.md"))
            self.assertFalse(safe_target(root, source, "/README.md"))
            self.assertFalse(safe_target(root, source, "file:///tmp/test"))
            self.assertTrue(safe_target(root, source, "https://example.com"))

    def test_secret_heuristic(self):
        self.assertIsNotNone(SECRET.search("ghp_" + "a" * 36))
        self.assertIsNotNone(SECRET.search("-----BEGIN " + "PRIVATE KEY-----"))
        self.assertIsNone(SECRET.search("example-token"))

    def test_private_drive_heuristic(self):
        self.assertIsNotNone(PRIVATE_DRIVE.search("https://" + "docs.google.com/document/d/example"))
        self.assertIsNone(PRIVATE_DRIVE.search("https://github.com/example"))

    def test_path_preflight_rejects_nonregular_and_escape(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / "plain.md").write_text("# fixture", encoding="utf-8")
            (root / "directory").mkdir()
            self.assertTrue(confined_regular(root, "plain.md"))
            for bad in ("directory", "missing", "../outside.md", "/plain.md",
                        "directory/../plain.md", "C:/plain.md", "directory\\plain.md"):
                with self.subTest(bad=bad):
                    self.assertFalse(confined_regular(root, bad))

    def test_git_symlink_modes_rejected_before_content_read(self):
        # Simulate core.symlinks=false: index says symlink, working tree is
        # a regular text file. Works without symlink privileges on Windows.
        for relative in ("docs/localized/README.pt-BR.md", "LICENSE"):
            with self.subTest(relative=relative), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp).resolve()
                subprocess.run(["git", "init", "-q"], cwd=root, check=True,
                               capture_output=True)
                fixture = root / relative
                fixture.parent.mkdir(parents=True, exist_ok=True)
                fixture.write_text("synthetic-link-target", encoding="utf-8")
                oid = subprocess.run(["git", "hash-object", "-w", "--stdin"],
                                     cwd=root, input=b"synthetic-link-target",
                                     check=True, capture_output=True).stdout.decode().strip()
                subprocess.run(["git", "update-index", "--add", "--cacheinfo",
                                "120000," + oid + "," + relative],
                               cwd=root, check=True, capture_output=True)
                self.assertTrue(fixture.is_file())
                _, preflight_errors = tracked_regular_files(root)
                self.assertIn("unsupported Git mode 120000: " + relative, preflight_errors)
                with patch.object(Path, "read_text", side_effect=AssertionError("premature read")):
                    errors, count = validate(root)
                self.assertIn("unsupported Git mode 120000: " + relative, errors)
                self.assertEqual(count, 0)

    def test_missing_required_files_fail_before_read(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            subprocess.run(["git", "init", "-q"], cwd=root, check=True,
                           capture_output=True)
            (root / "LICENSE").write_text("MIT License", encoding="utf-8")
            subprocess.run(["git", "add", "LICENSE"], cwd=root, check=True,
                           capture_output=True)
            with patch.object(Path, "read_text", side_effect=AssertionError("premature read")):
                errors, count = validate(root)
            self.assertIn("missing tracked locale: README.md", errors)
            self.assertEqual(count, 0)


    def test_requirements_accept_exact_hashed_lock(self):
        lock = "\n".join(["pytest==1.0.0 \\", HASH_A + " \\", HASH_B,
                           "iniconfig==2.0.0 \\", HASH_A, ""])
        self.assertEqual(requirement_errors("pytest==1.0.0\n", lock), [])
        for marker in ("== 'win32'", "!= 'emscripten'"):
            marked = lock.replace("iniconfig==2.0.0", f"iniconfig==2.0.0 ; sys_platform {marker}")
            self.assertEqual(requirement_errors("pytest==1.0.0\n", marked), [])

    def test_requirements_reject_loose_and_unhashed_entries(self):
        lock_ok = "pytest==1.0.0 \\\n" + HASH_A + "\n"
        self.assertIn("runtime.in line 1 is not an exact pin",
                      requirement_errors("pytest>=1.0\n", lock_ok))
        self.assertIn("lock entry without hashes: pytest",
                      requirement_errors("pytest==1.0.0\n", "pytest==1.0.0 \\\n"))
        self.assertIn("runtime.txt line 1 is not a pinned, hashed entry",
                      requirement_errors("", "pytest\n"))
        self.assertIn("lock version differs from runtime.in: pytest",
                      requirement_errors("pytest==2.0.0\n", lock_ok))
        self.assertIn("direct dependency missing from lock: pytest-cov",
                      requirement_errors("pytest-cov==1.0.0\n", lock_ok))
        self.assertIn("runtime.txt line 3 is not a pinned, hashed entry",
                      requirement_errors("", lock_ok + "--index-url https://example.com\n"))
        self.assertIn("runtime.txt line 1 is not a pinned, hashed entry",
                      requirement_errors("", "colorama==0.4.6 ; python_version < '4' \\\n" + HASH_A + "\n"))
        self.assertIn("runtime.txt has no locked packages", requirement_errors("", ""))

    def test_requirements_accept_the_windows_marker(self):
        lock = "colorama==0.4.6 ; sys_platform == 'win32' \\\n" + HASH_A + "\n"
        self.assertEqual(requirement_errors("colorama==0.4.6\n", lock), [])

    def test_repository_lock_is_fully_hashed(self):
        direct = (ROOT / "requirements/runtime.in").read_text(encoding="utf-8")
        lock = (ROOT / "requirements/runtime.txt").read_text(encoding="utf-8")
        self.assertEqual(requirement_errors(direct, lock), [])
        self.assertIn("pytest==", direct)

    def test_quality_tooling_uses_standard_library_only(self):
        for relative in ("scripts/validate.py", "scripts/validate_curriculum.py",
                         "scripts/lesson_code.py", "tests/test_lesson_code.py",
                         "stockroom/practice/check.py", "tests/test_bootstrap.py",
                         "tests/test_curriculum.py"):
            tree = ast.parse((ROOT / relative).read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    names = [alias.name for alias in node.names]
                elif isinstance(node, ast.ImportFrom) and node.level == 0:
                    names = [node.module]
                else:
                    continue
                for name in names:
                    top = name.split(".")[0]
                    with self.subTest(relative=relative, module=name):
                        self.assertTrue(top in sys.stdlib_module_names or top == "scripts")


if __name__ == "__main__":
    unittest.main()
