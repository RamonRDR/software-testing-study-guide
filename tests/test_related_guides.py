"""The related guides register is equal in the three languages and links only published versions."""
import re
import unittest

from scripts.presentation import GUIDES, ROOT

PAGE = "docs/specs/project-foundation/related-guides"
SUFFIXES = ("", ".pt-BR", ".es")
LINK = re.compile(r"\[[^\]]+\]\((https://github\.com/RamonRDR/([a-z-]+)/blob/(v\d+\.\d+\.\d+)/"
                  r"([^)]+?)(|\.pt-BR|\.es)\.md)\)")
OWN = "software-testing-study-guide"


def rows(suffix):
    """The two destinations of each row: (repository, tag, path) and the language suffix."""
    text = (ROOT / f"{PAGE}{suffix}.md").read_text(encoding="utf-8")
    lines = [line for line in text.splitlines() if "https://" in line]
    return [[match[1:] for match in LINK.findall(line)] for line in lines]


class RelatedGuidesTests(unittest.TestCase):
    def test_every_link_is_published_and_in_the_language_of_the_page(self):
        for suffix in SUFFIXES:
            with self.subTest(suffix=suffix):
                for row in rows(suffix):
                    self.assertEqual(len(row), 2)
                    self.assertEqual({link[3] for link in row}, {suffix})
                    self.assertEqual(row[0][0], OWN)

    def test_languages_have_the_same_destinations(self):
        english, *others = ([[link[:3] for link in row] for row in rows(suffix)] for suffix in SUFFIXES)
        for other in others:
            self.assertEqual(other, english)

    def test_every_guide_is_connected_in_the_order_of_the_readme(self):
        repositories = [row[1][0] for row in rows("")]
        self.assertEqual(list(dict.fromkeys(repositories)), [repository for _, repository, _ in GUIDES])

    def test_the_topics_of_this_guide_exist(self):
        for suffix in SUFFIXES:
            for row in rows(suffix):
                self.assertTrue((ROOT / f"{row[0][2]}{suffix}.md").is_file(), row[0][2])


if __name__ == "__main__":
    unittest.main()
