import unittest

from scripts.reference import GUIDE, LABELS, SUFFIXES, reference_errors

FILE = "# practice/m10/options/test_options.py\ndef test_one():\n    assert True\n"
CONSOLE = "$ python -m pytest -q practice/m10/options\n1 passed in 0.01s\n"


def page(locale, suffix):
    purpose, signature, example, lesson, run, navigation = LABELS[locale]
    entries = "".join(
        f"## `{name}`\n\n**{purpose}:** Text.\n\n**{signature}:** `{name} VALUE`\n\n"
        f"**{example}:**\n\n```python\n# from practice/m10/options/test_options.py\n"
        "def test_one():\n    assert True\n```\n\n"
        f"**{lesson}:** [One](../../modules/m00/one/README{suffix}.md)\n\n"
        for name in ("-k", "-x"))
    return (f"# Options\n\n[English](README.md) · [Português](README.pt-BR.md) · "
            f"[Español](README.es.md)\n\nIntroduction.\n\n{entries}"
            f"## {run}\n\n```text\n{CONSOLE}```\n\n"
            f"## {navigation}\n\n[Guide](../../{GUIDE[locale]})\n")


class ReferenceTests(unittest.TestCase):
    def setUp(self):
        def entry(kind, folder, **extra):
            return {"type": kind, "status": "published",
                    "titles": dict.fromkeys(SUFFIXES, "Options"),
                    "localizedPaths": {k: f"{folder}/README{s}.md" for k, s in SUFFIXES.items()},
                    **extra}
        self.manifest = {"modules": [
            {"id": "M00", "entries": [entry("lesson", "modules/m00/one")]},
            {"id": "M10", "entries": [entry("reference-category", "reference/options",
                                            targetEntries=2)]}]}
        self.contents = {"stockroom/practice/m10/options/test_options.py": FILE}
        for locale, suffix in SUFFIXES.items():
            self.contents[f"reference/options/README{suffix}.md"] = page(locale, suffix)

    def assert_error(self, old, new, message, suffixes=("",)):
        for suffix in suffixes:
            path = f"reference/options/README{suffix}.md"
            self.assertIn(old, self.contents[path])
            self.contents[path] = self.contents[path].replace(old, new, 1)
        errors = reference_errors(self.manifest, self.contents)
        self.assertTrue(any(message in error for error in errors), errors)

    def test_matching_pages(self):
        self.assertEqual(reference_errors(self.manifest, self.contents), [])

    def test_planned_category_is_ignored(self):
        self.manifest["modules"][1]["entries"][0]["status"] = "planned"
        self.contents.clear()
        self.assertEqual(reference_errors(self.manifest, self.contents), [])

    def test_missing_entry(self):
        self.manifest["modules"][1]["entries"][0]["targetEntries"] = 3
        self.assert_error("Text.", "Text.", "3 entries are required")

    def test_missing_field(self):
        self.assert_error("**Purpose:** Text.\n\n", "", "fields missing or out of order")

    def test_field_in_another_language(self):
        self.assert_error("**Firma:**", "**Signature:**", "fields missing", (".es",))

    def test_signature_needs_code(self):
        self.assert_error("`-k VALUE`", "-k VALUE", "fields missing or out of order")

    def test_repeated_entry(self):
        self.assert_error("## `-x`", "## `-k`", "repeated entry")

    def test_entries_differ_between_languages(self):
        self.assert_error("## `-x`", "## `-q`", "entries differ", (".pt-BR",))

    def test_link_must_be_a_published_lesson(self):
        self.assert_error("m00/one/", "m00/two/", "link to a published lesson")

    def test_link_must_keep_the_language(self):
        self.assert_error("one/README.es.md", "one/README.md", "link to a published lesson", (".es",))

    def test_example_needs_a_source(self):
        self.assert_error("# from practice/m10/options/test_options.py\n", "",
                          "example without a source", SUFFIXES.values())

    def test_example_must_match_the_file(self):
        self.assert_error("assert True", "assert 1", "passage not found", SUFFIXES.values())

    def test_a_command_is_required(self):
        self.assert_error("$ python -m pytest", "$ pytest", "no command runs", SUFFIXES.values())

    def test_missing_final_section(self):
        self.assert_error("## Navigation", "## More", "missing final sections")

    def test_missing_introduction(self):
        self.assert_error("Introduction.\n\n", "", "one introduction line")

    def test_missing_guide_link(self):
        self.assert_error("[Guide](../../README.md)", "Guide", "missing link to the guide")


if __name__ == "__main__":
    unittest.main()
