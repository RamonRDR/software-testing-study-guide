import unittest

from scripts.lesson_code import anchor, blocks, consoles, lesson_code_errors

FILE = "# practice/m00/one/example/test_one.py\nassert True\n"
LESSON = "# One\n\n```python\n" + FILE + "```\n\n[Answer](../answers/README{}.md#{})\n"
TITLES = {"en": "One", "pt-BR": "Área", "es": "Uno"}
SUFFIXES = {"en": "", "pt-BR": ".pt-BR", "es": ".es"}


class LessonCodeTests(unittest.TestCase):
    def setUp(self):
        paths = {k: f"modules/m00/one/README{s}.md" for k, s in SUFFIXES.items()}
        self.manifest = {"modules": [{"id": "M00", "entries": [{
            "type": "lesson", "status": "published", "titles": TITLES,
            "localizedPaths": paths}]}]}
        self.contents = {"stockroom/practice/m00/one/example/test_one.py": FILE}
        for locale, suffix in SUFFIXES.items():
            self.contents[paths[locale]] = LESSON.format(suffix, anchor(TITLES[locale]))
            self.contents[f"modules/m00/answers/README{suffix}.md"] = (
                f"# Answers\n\n## {TITLES[locale]}\n\nText.\n")

    def errors(self):
        return lesson_code_errors(self.manifest, self.contents)

    def assert_error(self, text):
        self.assertTrue(any(text in error for error in self.errors()), self.errors())

    def test_matching_lesson(self):
        self.assertEqual(self.errors(), [])

    def test_code_changed_in_one_language(self):
        path = "modules/m00/one/README.es.md"
        self.contents[path] = self.contents[path].replace("True", "False")
        self.assert_error("README.es.md: code blocks differ")

    def test_code_different_from_the_file(self):
        self.contents["stockroom/practice/m00/one/example/test_one.py"] += "\n"
        self.assert_error("block differs from practice/m00/one/example/test_one.py")

    def test_code_from_a_missing_file(self):
        del self.contents["stockroom/practice/m00/one/example/test_one.py"]
        self.assert_error("block differs from")

    def test_passage_of_a_file(self):
        self.contents["stockroom/stockroom/rules.py"] = "import re\n\n\ndef one():\n    return 1\n"
        for path in list(self.contents):
            if "/one/README" in path:
                self.contents[path] += "\n```python\n# from stockroom/rules.py\ndef one():\n    return 1\n```\n"
        self.assertEqual(self.errors(), [])
        self.contents["stockroom/stockroom/rules.py"] = "def one():\n    return 2\n"
        self.assert_error("passage not found in stockroom/rules.py")

    def test_missing_answers_file(self):
        del self.contents["modules/m00/answers/README.es.md"]
        self.assert_error("README.es.md: missing answers file")

    def test_missing_answer_for_a_lesson(self):
        self.contents["modules/m00/answers/README.md"] = "# Answers\n"
        self.assert_error("one answer per lesson")

    def test_missing_link_to_the_answer(self):
        path = "modules/m00/one/README.pt-BR.md"
        self.contents[path] = self.contents[path].replace("#área", "")
        self.assert_error("README.pt-BR.md: missing link to its answer")

    def test_planned_lessons_are_ignored(self):
        self.manifest["modules"][0]["entries"][0]["status"] = "planned"
        self.contents.clear()
        self.assertEqual(self.errors(), [])

    def test_blocks_and_consoles(self):
        text = "```bash\npython a.py\n```\n\n```text\n$ python a.py\nout\n```\n\n```text\nplain\n```\n"
        self.assertEqual([language for language, _ in blocks(text)], ["bash", "text", "text"])
        self.assertEqual(consoles(text), [("python a.py", "out\n")])


if __name__ == "__main__":
    unittest.main()
