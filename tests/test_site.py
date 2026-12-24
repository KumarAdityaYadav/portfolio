import unittest
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[1]

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links = []
        self.ids = []
        self.feed(path.read_text(encoding="utf-8"))
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        for key in ("href", "src"):
            if attrs.get(key):
                self.links.append(attrs[key])

class SiteTests(unittest.TestCase):
    def test_unique_ids(self):
        for path in ROOT.glob("*.html"):
            ids = Page(path).ids
            self.assertEqual(len(ids), len(set(ids)), path.name)
    def test_local_links(self):
        for path in ROOT.glob("*.html"):
            for link in Page(path).links:
                url = urlsplit(link)
                if url.scheme or url.netloc:
                    continue
                target = path.parent / unquote(url.path) if url.path else path
                self.assertTrue(target.exists(), f"{path.name}: {link}")
                if url.fragment and target.suffix == ".html":
                    self.assertIn(url.fragment, Page(target).ids, link)

if __name__ == "__main__":
    unittest.main()
