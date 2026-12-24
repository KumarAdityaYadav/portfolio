import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class PageSourceTests(unittest.TestCase):
    def test_replacement_chars(self):
        for path in ROOT.glob("*.html"):
            with self.subTest(page=path.name):
                source = path.read_text(encoding="utf-8")
                self.assertNotIn(chr(65533), source)

if __name__ == "__main__":
    unittest.main()
