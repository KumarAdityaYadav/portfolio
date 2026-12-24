import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class PageSourceTests(unittest.TestCase):
    def test_doctype(self):
        for path in ROOT.glob("*.html"):
            with self.subTest(page=path.name):
                source = path.read_text(encoding="utf-8")
                self.assertTrue(source.lstrip().lower().startswith('<!doctype html>'))

if __name__ == "__main__":
    unittest.main()
