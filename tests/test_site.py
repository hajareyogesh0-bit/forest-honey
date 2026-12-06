import unittest
from pathlib import Path
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]

class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.scripts = []
        self.titles = 0
    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "link" and attributes.get("rel") == "stylesheet":
            self.links.append(attributes.get("href"))
        if tag == "script" and attributes.get("src"):
            self.scripts.append(attributes["src"])
        if tag == "title":
            self.titles += 1

class WebsiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = (ROOT / "index.html").read_text(encoding="utf-8")
        cls.parser = PageParser()
        cls.parser.feed(cls.html)

    def test_page_title(self):
        self.assertEqual(self.parser.titles, 1)
        self.assertIn("NI Honey", self.html)

    def test_local_stylesheets_exist(self):
        self.assertIn("CSS/style.css", self.parser.links)
        for link in self.parser.links:
            if not link.startswith(("https://", "http://")):
                self.assertTrue((ROOT / link).is_file(), link)

    def test_local_scripts_exist(self):
        self.assertIn("JS/script.js", self.parser.scripts)
        for script in self.parser.scripts:
            if not script.startswith(("https://", "http://")):
                self.assertTrue((ROOT / script).is_file(), script)

    def test_expected_sections(self):
        for section in ("hero", "about", "products", "benefits", "contact"):
            self.assertIn(f'class="{section}"', self.html)

if __name__ == "__main__":
    unittest.main()
