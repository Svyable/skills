"""Static landing-page smoke checks; not a browser accessibility audit."""
from html.parser import HTMLParser
from pathlib import Path
import unittest
from urllib.parse import urlsplit

DOCS = Path(__file__).resolve().parents[1] / "docs"


class Landing(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.links = []
        self.tags = []
        self.text = []

    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        for key in ("href", "src"):
            if key in attrs:
                self.links.append(attrs[key])

    def handle_data(self, data):
        self.text.append(data)


class DocsTests(unittest.TestCase):
    def setUp(self):
        self.page = Landing()
        self.page.feed((DOCS / "index.html").read_text(encoding="utf-8"))

    def test_structure(self):
        self.assertEqual(self.page.tags.count("h1"), 1)
        self.assertIn("main", self.page.tags)
        self.assertEqual(len(self.page.ids), len(set(self.page.ids)))
        self.assertIn("styles.css", self.page.links)
        self.assertTrue((DOCS / ".nojekyll").exists())

    def test_local_links(self):
        for link in self.page.links:
            u = urlsplit(link)
            if not u.scheme and not u.netloc:
                if u.path:
                    self.assertTrue((DOCS / u.path).exists(), link)
                if u.fragment:
                    self.assertIn(u.fragment, self.page.ids, link)

    def test_canonical_stages_and_skill(self):
        text = " ".join(self.page.text)
        positions = [text.index(stage) for stage in ("Scan", "Plan", "Push", "Review", "Ship")]
        self.assertEqual(positions, sorted(positions))
        self.assertIn("https://github.com/Svyable/skills/blob/main/skills/sven/SKILL.md",
                      self.page.links)


if __name__ == "__main__":
    unittest.main()
