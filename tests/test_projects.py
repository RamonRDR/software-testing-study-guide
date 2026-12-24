import unittest

from scripts.projects import GUIDE, ROW, SECTIONS, SOLUTION, SUFFIXES, project_errors

RUBRIC = "| A | B |\n| --- | --- |\n| One | 1 |\n| Two | 1 |\n| Three | 1 |"
COMMAND = "python practice/check.py m09/one"


def document(title, names, bodies):
    return f"# {title}\n\n{ROW}\n\n" + "\n\n".join(
        f"## {name}\n\n{body}" for name, body in zip(names, bodies)) + "\n"


class ProjectTests(unittest.TestCase):
    def setUp(self):
        self.entry = {
            "id": "m09.one", "type": "project", "status": "published",
            "titles": dict.fromkeys(SUFFIXES, "One"), "recommendedSeniority": "mid-level",
            "objectives": {locale: ["Do it"] for locale in SUFFIXES},
            "localizedPaths": {k: f"projects/one/README{s}.md" for k, s in SUFFIXES.items()}}
        self.manifest = {"modules": [{"entries": [self.entry]}]}
        self.contents = {}
        for locale, suffix in SUFFIXES.items():
            guide = f"[Guide](../../{GUIDE[locale]}) · [Solution](solution/README{suffix}.md)"
            self.contents[f"projects/one/README{suffix}.md"] = document("One", SECTIONS[locale], [
                "Do it", "Mid-level", "Text.", "Text.", "Text.", "Text.",
                f"```bash\n{COMMAND}\n```", RUBRIC, "Text.", guide])
            title, names = SOLUTION[locale]
            back = f"[Guide](../../../{GUIDE[locale]}) · [Project](../README{suffix}.md)"
            self.contents[f"projects/one/solution/README{suffix}.md"] = document(
                f"One: {title}", names,
                ["Text.", f"```text\n$ {COMMAND} --solution\nok\n```", "Text.", "Text.", back])

    def assert_error(self, path, old, new, message):
        self.assertIn(old, self.contents[path])
        self.contents[path] = self.contents[path].replace(old, new, 1)
        errors = project_errors(self.manifest, self.contents)
        self.assertTrue(any(message in error for error in errors), errors)

    def test_matching_pages(self):
        self.assertEqual(project_errors(self.manifest, self.contents), [])

    def test_planned_project_is_ignored(self):
        self.entry["status"] = "planned"
        self.assertEqual(project_errors(self.manifest, {}), [])

    def test_missing_solution(self):
        del self.contents["projects/one/solution/README.es.md"]
        self.assertEqual(project_errors(self.manifest, self.contents),
                         ["projects/one/solution/README.es.md: missing project page"])

    def test_sections(self):
        self.assert_error("projects/one/README.md", "## Scenario", "## Story", "out of order")

    def test_empty_section(self):
        self.assert_error("projects/one/solution/README.md", "## Decisions\n\nText.",
                          "## Decisions", "out of order")

    def test_title_and_languages(self):
        self.assert_error("projects/one/README.es.md", "# One", "# Uno", "title and languages")

    def test_objective(self):
        self.assert_error("projects/one/README.md", "Do it", "Do this", "objective mismatch")

    def test_level(self):
        self.assert_error("projects/one/README.md", "Mid-level", "Senior", "recommended seniority")

    def test_rubric(self):
        self.assert_error("projects/one/README.md", "| Three | 1 |", "Three", "rubric needs a table")

    def test_link_to_the_solution(self):
        self.assert_error("projects/one/README.md", "solution/README.md", "../README.md",
                          "navigation without a required link")

    def test_checked_result(self):
        self.assert_error("projects/one/solution/README.md", " --solution", "",
                          "missing the checked result")

    def test_code_is_the_same(self):
        self.assert_error("projects/one/README.es.md", "practice/check.py", "practice/other.py",
                          "code blocks differ")


if __name__ == "__main__":
    unittest.main()
